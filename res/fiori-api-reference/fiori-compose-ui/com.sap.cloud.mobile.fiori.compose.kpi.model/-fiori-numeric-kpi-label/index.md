//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.kpi.model](../index.md)/[FioriNumericKpiLabel](index.md)

# FioriNumericKpiLabel

data class [FioriNumericKpiLabel](index.md)(val text: String, val color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, val alignment: [FioriNumericKpiAlignment](../-fiori-numeric-kpi-alignment/index.md) = FioriNumericKpiAlignment.END, val maxLines: Int = 2)

Data class that supplies the Label row with content and layout information to be displayed.

#### Parameters

JVM

| | |
|---|---|
| text | a String value for the Label text. |
| color | an optional [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md). If null, the default label color will be used. |
| alignment | an optional [FioriNumericKpiAlignment](../-fiori-numeric-kpi-alignment/index.md) defining the alignment of the label with regards to the Value row. Default is END. |
| maxLines | an optional Int value defining the max number of lines for the label row. Default is 2. |

## Constructors

| | |
|---|---|
| [FioriNumericKpiLabel](-fiori-numeric-kpi-label.md) | [JVM]<br>constructor(text: String, color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, alignment: [FioriNumericKpiAlignment](../-fiori-numeric-kpi-alignment/index.md) = FioriNumericKpiAlignment.END, maxLines: Int = 2) |

## Properties

| Name | Summary |
|---|---|
| [alignment](alignment.md) | [JVM]<br>val [alignment](alignment.md): [FioriNumericKpiAlignment](../-fiori-numeric-kpi-alignment/index.md) |
| [color](color.md) | [JVM]<br>val [color](color.md): [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null |
| [maxLines](max-lines.md) | [JVM]<br>val [maxLines](max-lines.md): Int = 2 |
| [text](text.md) | [JVM]<br>val [text](text.md): String |
