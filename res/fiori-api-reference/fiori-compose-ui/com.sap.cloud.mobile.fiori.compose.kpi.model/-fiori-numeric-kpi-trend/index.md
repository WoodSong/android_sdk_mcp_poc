//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.kpi.model](../index.md)/[FioriNumericKpiTrend](index.md)

# FioriNumericKpiTrend

data class [FioriNumericKpiTrend](index.md)(val type: [FioriNumericKpiTrendType](../-fiori-numeric-kpi-trend-type/index.md) = FioriNumericKpiTrendType.UP, val color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md) = FioriSemanticColors.NEUTRAL, val contentDescription: String? = &quot;&quot;)

Data class that supplies the Trend icon with information on type, color and content description.

#### Parameters

JVM

| | |
|---|---|
| type | an enum value for the Trend. Default is UP. |
| color | a [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md) object defining the color of the trend icon. |
| contentDescription | a String value defining the meaning of the trend used in Talkback. |

## Constructors

| | |
|---|---|
| [FioriNumericKpiTrend](-fiori-numeric-kpi-trend.md) | [JVM]<br>constructor(type: [FioriNumericKpiTrendType](../-fiori-numeric-kpi-trend-type/index.md) = FioriNumericKpiTrendType.UP, color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md) = FioriSemanticColors.NEUTRAL, contentDescription: String? = &quot;&quot;) |

## Properties

| Name | Summary |
|---|---|
| [color](color.md) | [JVM]<br>val [color](color.md): [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md) |
| [contentDescription](content-description.md) | [JVM]<br>val [contentDescription](content-description.md): String? |
| [type](type.md) | [JVM]<br>val [type](type.md): [FioriNumericKpiTrendType](../-fiori-numeric-kpi-trend-type/index.md) |
