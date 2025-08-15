//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriFilterChipData](index.md)

# FioriFilterChipData

data class [FioriFilterChipData](index.md) : Parcelable

#### Parameters

JVM

| | |
|---|---|
| id | the id of a chip in fiori chip cell |
| text | the value displayed in the chip |
| leadingIcon | displayed in the front of chip. it can be null |
| trailingIcon | displayed in the end of chip, it can be be null |
| alwaysExist | if this value set the true, this filter will always displayed in the filter bar even it is unselected. |
| sortCriteria | the sort by data |
| fastFilterList | the filter list for this chip, please set the same type filter in this list |
| onClick | the onclick even when this chip selected. |
| displayText | user can customize the displayed text. |
| isSelected | by default this value is null which mean the item's selected or not is base on fastFilterList. |

## Constructors

| | |
|---|---|
| [FioriFilterChipData](-fiori-filter-chip-data.md) | [JVM]<br>constructor(id: Int, text: String, leadingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, trailingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = FioriIcon(R.drawable.ic_sap_icon_dropdown), alwaysExist: Boolean = false, sortCriteria: [FioriChipSortUiState](../-fiori-chip-sort-ui-state/index.md), overrideText: @Composable(List&lt;[FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)&gt;) -&gt; String? = null, isSelected: Boolean? = null, onClick: () -&gt; Unit? = null)<br>constructor(id: Int, text: String, leadingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, trailingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = FioriIcon(R.drawable.ic_sap_icon_dropdown), alwaysExist: Boolean = false, fastFilterList: List&lt;[FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)&gt;, overrideText: @Composable(List&lt;[FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)&gt;) -&gt; String? = null, isSelected: Boolean? = null, onClick: () -&gt; Unit? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [alwaysExist](always-exist.md) | [JVM]<br>val [alwaysExist](always-exist.md): Boolean = false |
| [displayText](display-text.md) | [JVM]<br>val [displayText](display-text.md): @Composable(List&lt;[FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)&gt;) -&gt; String? = null |
| [fastFilterList](fast-filter-list.md) | [JVM]<br>val [fastFilterList](fast-filter-list.md): List&lt;[FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)&gt; |
| [id](id.md) | [JVM]<br>val [id](id.md): Int |
| [isActiveDerived](is-active-derived.md) | [JVM]<br>val [isActiveDerived](is-active-derived.md): State&lt;Boolean&gt; |
| [isSelected](is-selected.md) | [JVM]<br>var [isSelected](is-selected.md): Boolean? |
| [leadingIcon](leading-icon.md) | [JVM]<br>val [leadingIcon](leading-icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [onClick](on-click.md) | [JVM]<br>val [onClick](on-click.md): () -&gt; Unit? = null |
| [sortCriteria](sort-criteria.md) | [JVM]<br>val [sortCriteria](sort-criteria.md): [FioriChipSortUiState](../-fiori-chip-sort-ui-state/index.md)? |
| [text](text.md) | [JVM]<br>var [text](text.md): String |
| [trailingIcon](trailing-icon.md) | [JVM]<br>val [trailingIcon](trailing-icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
