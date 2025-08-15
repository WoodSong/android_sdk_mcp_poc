//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepprogress](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [StepList](-step-list/index.md) | [JVM]<br>class [StepList](-step-list/index.md)<br>This class manages the Step List |
| [StepperProgressTestTags](-stepper-progress-test-tags/index.md) | [JVM]<br>class [StepperProgressTestTags](-stepper-progress-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [StepperProgress](-stepper-progress.md). |
| [StepperProgressTestTagsManager](-stepper-progress-test-tags-manager/index.md) | [JVM]<br>class [StepperProgressTestTagsManager](-stepper-progress-test-tags-manager/index.md)(val tags: [StepperProgressTestTags](-stepper-progress-test-tags/index.md) = StepperProgressTestTags.Builder().build())<br>Manages the test tags for the [StepperProgress](-stepper-progress.md). |
| [StepProgressColors](-step-progress-colors/index.md) | [JVM]<br>data class [StepProgressColors](-step-progress-colors/index.md)(var defaultCircleColor: Color, var activeCircleColor: Color, var activeLineColor: Color, var completeCircleColor: Color, var errorCircleColor: Color, var errorNumberNegativeColor: Color, var defaultNumberColor: Color, var completeNumberColor: Color, var activeNumberColor: Color, var stepNameTextStyleSubTitleColor: Color, var errorActiveCircleColor: Color, var errorActiveBackgroundColor: Color, var readOnlyCircleColor: Color, var readOnlyBackGroundColor: Color) |
| [StepProgressDefaults](-step-progress-defaults/index.md) | [JVM]<br>object [StepProgressDefaults](-step-progress-defaults/index.md)<br>The object to keep customizable Default colors and fonts |
| [StepProgressFonts](-step-progress-fonts/index.md) | [JVM]<br>data class [StepProgressFonts](-step-progress-fonts/index.md)(var stepNameTextStyleBody: TextStyle, var stepNameTextStyleSubTitle: TextStyle, var numberTextStyle: TextStyle) |
| [StepProgressNode](-step-progress-node/index.md) | [JVM]<br>class [StepProgressNode](-step-progress-node/index.md)(id: Int, stepState: [StepProgressNode.StepStates](-step-progress-node/-step-states/index.md) = StepStates.READ_ONLY, stepType: [StepProgressNode.StepType](-step-progress-node/-step-type/index.md) = StepType.DYNAMIC, direction: [StepProgressNode.NodeDirection](-step-progress-node/-node-direction/index.md))<br>StepProgressNode represent each step in the list of steps |
| [StepProgressNodeRippleConfiguration](-step-progress-node-ripple-configuration/index.md) | [JVM]<br>class [StepProgressNodeRippleConfiguration](-step-progress-node-ripple-configuration/index.md) |
| [StepsNodeData](-steps-node-data/index.md) | [JVM]<br>class [StepsNodeData](-steps-node-data/index.md)(var stepName: CharSequence, var stepStates: [StepProgressNode.StepStates](-step-progress-node/-step-states/index.md) = StepProgressNode.StepStates.DEFAULT, var stepType: [StepProgressNode.StepType](-step-progress-node/-step-type/index.md) = StepProgressNode.StepType.REGULAR, var data: Any? = null)<br>Class for Steps Node Data |

## Functions

| Name | Summary |
|---|---|
| [StepperProgress](-stepper-progress.md) | [JVM]<br>@Composable<br>fun [StepperProgress](-stepper-progress.md)(stepList: [StepList](-step-list/index.md), modifier: Modifier = Modifier, colors: [StepProgressColors](-step-progress-colors/index.md) = StepProgressDefaults.colors(), fonts: [StepProgressFonts](-step-progress-fonts/index.md) = StepProgressDefaults.fonts(), direction: [StepProgressNode.NodeDirection](-step-progress-node/-node-direction/index.md) = StepProgressNode.NodeDirection.HORIZONTAL, onNodeClick: (index: Int) -&gt; Unit = fun (index: Int){         stepList.currentDataItem = index         stepList.updateList()     }, leftHeaderText: CharSequence? = null, rightButtonText: CharSequence? = null, onRightButtonClick: () -&gt; Unit? = null, details: @Composable() -&gt; Unit? = null)<br>Composable for Step Progress UI element. |

## Properties

| Name | Summary |
|---|---|
| [LocalStepperProgressTestTagsManager](-local-stepper-progress-test-tags-manager.md) | [JVM]<br>val [LocalStepperProgressTestTagsManager](-local-stepper-progress-test-tags-manager.md): ProvidableCompositionLocal&lt;[StepperProgressTestTagsManager](-stepper-progress-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [StepperProgressTestTagsManager](-stepper-progress-test-tags-manager/index.md). |
