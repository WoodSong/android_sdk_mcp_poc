//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[LabelButton](index.md)

# LabelButton

data class [LabelButton](index.md)(val label: String, var onClickWithIndex: (Int?, [CellCommonData](../-cell-common-data/index.md)?) -&gt; Unit = { _, _ -&gt; }, var semanticType: [FioriButtonSemanticType](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) = FioriButtonSemanticType.Neutral, var enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))

Represents a button with a label that can trigger an action within an ObjectCell.

#### Parameters

JVM

| | |
|---|---|
| label | the text label displayed on the button. |
| onClickWithIndex | a lambda function that takes an optional index and [CellCommonData](../-cell-common-data/index.md) and defines what happens when the button is clicked. Default is an empty action. |
| semanticType | the semantic type of the button, default is [FioriButtonSemanticType.Neutral](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/-neutral/index.md). |

## Constructors

| | |
|---|---|
| [LabelButton](-label-button.md) | [JVM]<br>constructor(label: String, onClick: () -&gt; Unit, semanticType: [FioriButtonSemanticType](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md), enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))constructor(label: String, onClick: () -&gt; Unit, enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))constructor(label: String, onClick: () -&gt; Unit)constructor(label: String, onClickWithIndex: (Int?, [CellCommonData](../-cell-common-data/index.md)?) -&gt; Unit = { _, _ -&gt; }, semanticType: [FioriButtonSemanticType](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) = FioriButtonSemanticType.Neutral, enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true)) |

## Properties

| Name | Summary |
|---|---|
| [enabled](enabled.md) | [JVM]<br>var [enabled](enabled.md): MutableState&lt;Boolean&gt; |
| [label](label.md) | [JVM]<br>val [label](label.md): String |
| [onClickWithIndex](on-click-with-index.md) | [JVM]<br>var [onClickWithIndex](on-click-with-index.md): (Int?, [CellCommonData](../-cell-common-data/index.md)?) -&gt; Unit |
| [semanticType](semantic-type.md) | [JVM]<br>var [semanticType](semantic-type.md): [FioriButtonSemanticType](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) |
