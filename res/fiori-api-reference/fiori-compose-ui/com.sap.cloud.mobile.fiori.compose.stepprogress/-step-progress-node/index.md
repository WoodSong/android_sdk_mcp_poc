//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepprogress](../index.md)/[StepProgressNode](index.md)

# StepProgressNode

[JVM]\
class [StepProgressNode](index.md)(id: Int, stepState: [StepProgressNode.StepStates](-step-states/index.md) = StepStates.READ_ONLY, stepType: [StepProgressNode.StepType](-step-type/index.md) = StepType.DYNAMIC, direction: [StepProgressNode.NodeDirection](-node-direction/index.md))

StepProgressNode represent each step in the list of steps

## Constructors

| | |
|---|---|
| [StepProgressNode](-step-progress-node.md) | [JVM]<br>constructor(id: Int, stepState: [StepProgressNode.StepStates](-step-states/index.md) = StepStates.READ_ONLY, stepType: [StepProgressNode.StepType](-step-type/index.md) = StepType.DYNAMIC, direction: [StepProgressNode.NodeDirection](-node-direction/index.md)) |

## Types

| Name | Summary |
|---|---|
| [NodeDirection](-node-direction/index.md) | [JVM]<br>enum [NodeDirection](-node-direction/index.md) : Enum&lt;[StepProgressNode.NodeDirection](-node-direction/index.md)&gt; <br>The direction of the Step nodes. This is basically the orientation of the node |
| [StepNameLocation](-step-name-location/index.md) | [JVM]<br>enum [StepNameLocation](-step-name-location/index.md) : Enum&lt;[StepProgressNode.StepNameLocation](-step-name-location/index.md)&gt; <br>Denoted if the step name is below the node circle or to the right of the node circle |
| [StepStates](-step-states/index.md) | [JVM]<br>enum [StepStates](-step-states/index.md) : Enum&lt;[StepProgressNode.StepStates](-step-states/index.md)&gt; <br>As per design these are the values of different states. The name itself give an idea of the state |
| [StepType](-step-type/index.md) | [JVM]<br>enum [StepType](-step-type/index.md) : Enum&lt;[StepProgressNode.StepType](-step-type/index.md)&gt; <br>Type of the node. Regular or Dynamic. They will have different UI shapes |

## Functions

| Name | Summary |
|---|---|
| [getMeasuredTextWidth](get-measured-text-width.md) | [JVM]<br>@Composable<br>fun [getMeasuredTextWidth](get-measured-text-width.md)(text: String, style: TextStyle, maxWidth: Dp = 0.dp): TextLayoutResult<br>This function given a string and the style returns the TextLayoutResult that can be stored and reused |
| [ProgressNode](-progress-node.md) | [JVM]<br>@Composable<br>fun [ProgressNode](-progress-node.md)(modifier: Modifier = Modifier, stepNameLocation: [StepProgressNode.StepNameLocation](-step-name-location/index.md), regularCircleSize: Dp = 28.dp, dynamicCircleSize: Dp = 18.dp, onNodeClick: (index: Int) -&gt; Unit)<br>The composable to display the ProgressNode |

## Properties

| Name | Summary |
|---|---|
| [isLastNode](is-last-node.md) | [JVM]<br>var [isLastNode](is-last-node.md): Boolean<br>This mark the node as last node for special logical treatment |
