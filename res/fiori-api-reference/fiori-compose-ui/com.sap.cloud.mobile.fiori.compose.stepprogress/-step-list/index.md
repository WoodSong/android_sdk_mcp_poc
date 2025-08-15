//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepprogress](../index.md)/[StepList](index.md)

# StepList

[JVM]\
class [StepList](index.md)

This class manages the Step List

## Constructors

| | |
|---|---|
| [StepList](-step-list.md) | [JVM]<br>constructor() |

## Functions

| Name | Summary |
|---|---|
| [addNodeData](add-node-data.md) | [JVM]<br>fun [addNodeData](add-node-data.md)(nodeData: [StepsNodeData](../-steps-node-data/index.md))<br>Add data to the the end of the current steps. |
| [getCurrentData](get-current-data.md) | [JVM]<br>fun [getCurrentData](get-current-data.md)(): [StepsNodeData](../-steps-node-data/index.md) |
| [isDataVisible](is-data-visible.md) | [JVM]<br>fun [isDataVisible](is-data-visible.md)(index: Int): Boolean<br>Given an index this function will return if the data is visible or not |
| [ObserveDataChange](-observe-data-change.md) | [JVM]<br>@Composable<br>inline fun [ObserveDataChange](-observe-data-change.md)(body: @Composable() -&gt; Unit)<br>This composable function help to observe change in the data. Any change done to the call to updateData will cause the recompose of the enclosing block |
| [scrollToDataItem](scroll-to-data-item.md) | [JVM]<br>fun [scrollToDataItem](scroll-to-data-item.md)(index: Int)<br>Scroll to a specific data item given by index |
| [updateList](update-list.md) | [JVM]<br>fun [updateList](update-list.md)()<br>Update the data to signal that data has changed. To trigger recompose after data change This function need to be called. |

## Properties

| Name | Summary |
|---|---|
| [currentDataItem](current-data-item.md) | [JVM]<br>var [currentDataItem](current-data-item.md): Int<br>Current Data Item. This will be used for accessing the logically selected data item |
| [isDirty](is-dirty.md) | [JVM]<br>var [isDirty](is-dirty.md): MutableState&lt;Boolean&gt;<br>Indicate if the data is dirty or not |
| [stepDataList](step-data-list.md) | [JVM]<br>var [stepDataList](step-data-list.md): ArrayList&lt;[StepsNodeData](../-steps-node-data/index.md)&gt;<br>List of Steps |
