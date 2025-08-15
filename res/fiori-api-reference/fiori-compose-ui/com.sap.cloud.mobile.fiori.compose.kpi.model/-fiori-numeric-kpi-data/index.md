//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.kpi.model](../index.md)/[FioriNumericKpiData](index.md)

# FioriNumericKpiData

data class [FioriNumericKpiData](index.md)(val value: String, val size: [FioriNumericKpiSize](../-fiori-numeric-kpi-size/index.md) = FioriNumericKpiSize.SMALL, val valueBeforePrefix: String? = null, val prefix: String? = null, val suffix: String? = null, val color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, val trend: [FioriNumericKpiTrend](../-fiori-numeric-kpi-trend/index.md)? = null, val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val label: [FioriNumericKpiLabel](../-fiori-numeric-kpi-label/index.md)? = null, val useIntrinsicSize: Boolean = true)

Data class that supplies the FioriNumericKpi with content and layout information to be displayed.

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

## Constructors

| | |
|---|---|
| [FioriNumericKpiData](-fiori-numeric-kpi-data.md) | [JVM]<br>constructor(value: String, size: [FioriNumericKpiSize](../-fiori-numeric-kpi-size/index.md) = FioriNumericKpiSize.SMALL, valueBeforePrefix: String? = null, prefix: String? = null, suffix: String? = null, color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, trend: [FioriNumericKpiTrend](../-fiori-numeric-kpi-trend/index.md)? = null, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, label: [FioriNumericKpiLabel](../-fiori-numeric-kpi-label/index.md)? = null, useIntrinsicSize: Boolean = true) |

## Properties

| Name | Summary |
|---|---|
| [color](color.md) | [JVM]<br>val [color](color.md): [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [label](label.md) | [JVM]<br>val [label](label.md): [FioriNumericKpiLabel](../-fiori-numeric-kpi-label/index.md)? = null |
| [prefix](prefix.md) | [JVM]<br>val [prefix](prefix.md): String? = null |
| [size](size.md) | [JVM]<br>val [size](size.md): [FioriNumericKpiSize](../-fiori-numeric-kpi-size/index.md) |
| [suffix](suffix.md) | [JVM]<br>val [suffix](suffix.md): String? = null |
| [trend](trend.md) | [JVM]<br>val [trend](trend.md): [FioriNumericKpiTrend](../-fiori-numeric-kpi-trend/index.md)? = null |
| [useIntrinsicSize](use-intrinsic-size.md) | [JVM]<br>val [useIntrinsicSize](use-intrinsic-size.md): Boolean = true |
| [value](value.md) | [JVM]<br>val [value](value.md): String |
| [valueBeforePrefix](value-before-prefix.md) | [JVM]<br>val [valueBeforePrefix](value-before-prefix.md): String? = null |
