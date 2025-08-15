//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[SearchData](index.md)/[SearchData](-search-data.md)

# SearchData

[JVM]\
constructor(enabled: Boolean = false, onQueryChange: (String) -&gt; List&lt;Int&gt;? = null)

#### Parameters

JVM

| | |
|---|---|
| enabled | whether search is enabled or not. The default value is false. |
| onQueryChange | the callback to be invoked when the user updates the search query. The updated query comes as a parameter of the callback and a list of the [ListPickerItem.id](../-list-picker-item/id.md) matching the search query should be returned. A default implementation for the String [ListPicker](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker.md) is provided. |
