//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepprogress](../index.md)/[StepList](index.md)/[ObserveDataChange](-observe-data-change.md)

# ObserveDataChange

[JVM]\

@Composable

inline fun [ObserveDataChange](-observe-data-change.md)(body: @Composable() -&gt; Unit)

This composable function help to observe change in the data. Any change done to the call to updateData will cause the recompose of the enclosing block

#### Parameters

JVM

| | |
|---|---|
| body | enclosing composable block. var list: StepList = StepList() data.observeDataChange { //Composable code goes here } |
