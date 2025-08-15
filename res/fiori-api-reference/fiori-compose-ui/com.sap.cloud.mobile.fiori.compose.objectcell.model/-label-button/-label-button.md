//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[LabelButton](index.md)/[LabelButton](-label-button.md)

# LabelButton

[JVM]\
constructor(label: String, onClick: () -&gt; Unit, semanticType: [FioriButtonSemanticType](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md), enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))

constructor(label: String, onClick: () -&gt; Unit, enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))

constructor(label: String, onClick: () -&gt; Unit)

[JVM]\
constructor(label: String, onClickWithIndex: (Int?, [CellCommonData](../-cell-common-data/index.md)?) -&gt; Unit = { _, _ -&gt; }, semanticType: [FioriButtonSemanticType](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) = FioriButtonSemanticType.Neutral, enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))

#### Parameters

JVM

| | |
|---|---|
| label | the text label displayed on the button. |
| onClickWithIndex | a lambda function that takes an optional index and [CellCommonData](../-cell-common-data/index.md) and defines what happens when the button is clicked. Default is an empty action. |
| semanticType | the semantic type of the button, default is [FioriButtonSemanticType.Neutral](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/-neutral/index.md). |
