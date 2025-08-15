//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepprogress](index.md)/[StepperProgress](-stepper-progress.md)

# StepperProgress

[JVM]\

@Composable

fun [StepperProgress](-stepper-progress.md)(stepList: [StepList](-step-list/index.md), modifier: Modifier = Modifier, colors: [StepProgressColors](-step-progress-colors/index.md) = StepProgressDefaults.colors(), fonts: [StepProgressFonts](-step-progress-fonts/index.md) = StepProgressDefaults.fonts(), direction: [StepProgressNode.NodeDirection](-step-progress-node/-node-direction/index.md) = StepProgressNode.NodeDirection.HORIZONTAL, onNodeClick: (index: Int) -&gt; Unit = fun (index: Int){
        stepList.currentDataItem = index
        stepList.updateList()
    }, leftHeaderText: CharSequence? = null, rightButtonText: CharSequence? = null, onRightButtonClick: () -&gt; Unit? = null, details: @Composable() -&gt; Unit? = null)

Composable for Step Progress UI element.

The [StepperProgressTestTags](-stepper-progress-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| stepList | This parameter represents type of  [StepList](-step-list/index.md) representing the StepProgress |
| modifier | Modifier specification if not default |
| colors | [StepProgressColors](-step-progress-colors/index.md) values by default. User can specify custom colors     Using this the colors can be customized |
| fonts | [StepProgressFonts](-step-progress-fonts/index.md) values by default. User can specify custom fonts.     Using this the fonts can be customized |
| direction | direction of the Step Progress Vertical or Horizontal     StepProgress.NodeDirection |
| onNodeClick | Event handler for node click |
| leftHeaderText | Text for the Left side of the header This is used only for     StepProgress.NodeDirection.HORIZONTAL direction |
| rightButtonText | the right button text for the ButtonText on the header |
| onRightButtonClick | event handler to modify the right Button click |
| details | Composable content to be displayed along with the step progress |
