//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[SearchData](index.md)/[onQueryChange](on-query-change.md)

# onQueryChange

[JVM]\
val [onQueryChange](on-query-change.md): (String) -&gt; List&lt;Int&gt;? = null

#### Parameters

JVM

| | |
|---|---|
| onQueryChange | the callback to be invoked when the user updates the search query. The updated query comes as a parameter of the callback and a list of the [ListPickerItem.id](../-list-picker-item/id.md) matching the search query should be returned. A default implementation for the String [ListPicker](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker.md) is provided. |
