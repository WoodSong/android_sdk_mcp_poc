//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[SearchData](index.md)

# SearchData

data class [SearchData](index.md)(val enabled: Boolean = false, val onQueryChange: (String) -&gt; List&lt;Int&gt;? = null) : Parcelable

Data class for the List Picker search functionality.

#### Parameters

JVM

| | |
|---|---|
| enabled | whether search is enabled or not. The default value is false. |
| onQueryChange | the callback to be invoked when the user updates the search query. The updated query comes as a parameter of the callback and a list of the [ListPickerItem.id](../-list-picker-item/id.md) matching the search query should be returned. A default implementation for the String [ListPicker](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker.md) is provided. |

## Constructors

| | |
|---|---|
| [SearchData](-search-data.md) | [JVM]<br>constructor(enabled: Boolean = false, onQueryChange: (String) -&gt; List&lt;Int&gt;? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [enabled](enabled.md) | [JVM]<br>val [enabled](enabled.md): Boolean = false |
| [onQueryChange](on-query-change.md) | [JVM]<br>val [onQueryChange](on-query-change.md): (String) -&gt; List&lt;Int&gt;? = null |
