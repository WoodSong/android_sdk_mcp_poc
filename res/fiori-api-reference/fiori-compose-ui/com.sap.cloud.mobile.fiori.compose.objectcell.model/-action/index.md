//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[Action](index.md)

# Action

data class [Action](index.md)(val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), var onClickWithIndex: (Int?, [CellCommonData](../-cell-common-data/index.md)?) -&gt; Unit = { _, _ -&gt; }, var enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))

Represents an action that can be performed within an ObjectCell, defined by an icon and an action.

#### Parameters

JVM

| | |
|---|---|
| icon | the [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) representing the action icon. |
| onClickWithIndex | a lambda function that takes an optional index and [CellCommonData](../-cell-common-data/index.md) and defines what happens when the action is clicked. Default is an empty action. |
| enabled | a MutableState indicating whether the action is enabled, default is true. |

## Constructors

| | |
|---|---|
| [Action](-action.md) | [JVM]<br>constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), onClick: () -&gt; Unit, enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true))constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), onClickWithIndex: (Int?, [CellCommonData](../-cell-common-data/index.md)?) -&gt; Unit = { _, _ -&gt; }, enabled: MutableState&lt;Boolean&gt; = mutableStateOf(true)) |

## Properties

| Name | Summary |
|---|---|
| [enabled](enabled.md) | [JVM]<br>var [enabled](enabled.md): MutableState&lt;Boolean&gt; |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) |
| [iconState](icon-state.md) | [JVM]<br>val [iconState](icon-state.md): MutableState&lt;[FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)&gt; |
| [onClickWithIndex](on-click-with-index.md) | [JVM]<br>var [onClickWithIndex](on-click-with-index.md): (Int?, [CellCommonData](../-cell-common-data/index.md)?) -&gt; Unit |
