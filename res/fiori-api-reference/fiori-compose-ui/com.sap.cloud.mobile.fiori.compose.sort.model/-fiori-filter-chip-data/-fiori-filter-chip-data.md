//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriFilterChipData](index.md)/[FioriFilterChipData](-fiori-filter-chip-data.md)

# FioriFilterChipData

[JVM]\
constructor(id: Int, text: String, leadingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, trailingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = FioriIcon(R.drawable.ic_sap_icon_dropdown), alwaysExist: Boolean = false, sortCriteria: [FioriChipSortUiState](../-fiori-chip-sort-ui-state/index.md), overrideText: @Composable(List&lt;[FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)&gt;) -&gt; String? = null, isSelected: Boolean? = null, onClick: () -&gt; Unit? = null)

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
| overrideText | customize the display text of a chip and it will override the default text of a chip |
| isSelected | by default this value is null which mean the item's selected or not is base on fastFilterList. |
| onClick | the onclick even when this chip selected.By default it's null unless user want to customize it |

[JVM]\
constructor(id: Int, text: String, leadingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, trailingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = FioriIcon(R.drawable.ic_sap_icon_dropdown), alwaysExist: Boolean = false, fastFilterList: List&lt;[FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)&gt;, overrideText: @Composable(List&lt;[FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)&gt;) -&gt; String? = null, isSelected: Boolean? = null, onClick: () -&gt; Unit? = null)

#### Parameters

JVM

| | |
|---|---|
| id | the id of a chip in fiori chip cell |
| text | the value displayed in the chip |
| leadingIcon | displayed in the front of chip. it can be null |
| trailingIcon | displayed in the end of chip, it can be be null |
| alwaysExist | if this value set the true, this filter will always displayed in the filter bar even it is unselected. |
| fastFilterList | the filter list for this chip, please set the same type filter in this list |
| overrideText | customize the display text of a chip and it will override the default text of a chip |
| isSelected | by default this value is null which mean the item's selected or not is base on fastFilterList. |
| onClick | the onclick even when this chip selected.By default it's null unless user want to customize it |
