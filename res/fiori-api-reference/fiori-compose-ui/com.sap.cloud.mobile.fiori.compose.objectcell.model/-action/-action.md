//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[Action](index.md)/[Action](-action.md)

# Action

[JVM]\
constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), onClick: () -&gt; Unit, enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))

[JVM]\
constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), onClickWithIndex: (Int?, [CellCommonData](../-cell-common-data/index.md)?) -&gt; Unit = { _, _ -&gt; }, enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))

#### Parameters

JVM

| | |
|---|---|
| icon | the [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) representing the action icon. |
| onClickWithIndex | a lambda function that takes an optional index and [CellCommonData](../-cell-common-data/index.md) and defines what happens when the action is clicked. Default is an empty action. |
| enabled | a MutableState indicating whether the action is enabled, default is true. |
