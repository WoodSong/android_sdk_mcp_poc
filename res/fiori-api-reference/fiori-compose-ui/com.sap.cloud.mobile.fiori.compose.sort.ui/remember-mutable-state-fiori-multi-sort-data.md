//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.ui](index.md)/[rememberMutableStateFioriMultiSortData](remember-mutable-state-fiori-multi-sort-data.md)

# rememberMutableStateFioriMultiSortData

[JVM]\

@Composable

fun [rememberMutableStateFioriMultiSortData](remember-mutable-state-fiori-multi-sort-data.md)(criterionLabel: String, isSelected: Boolean = false, isAscendingOrder: Boolean = true, ascendingOrderLabel: String, descendingOrderLabel: String): MutableState&lt;[FioriMultiSortData](../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-multi-sort-data/index.md)&gt;

remember a mutableStateOf [FioriMultiSortData](../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-multi-sort-data/index.md).

[rememberMutableStateFioriMultiSortData](remember-mutable-state-fiori-multi-sort-data.md) should be used to construct the parameter for compose function rememberSaveableStateFioriMultiSortDataList

#### Parameters

JVM

| | |
|---|---|
| criterionLabel | label of the sort order criterion. |
| isSelected | true means the criterion was selected for sorting. Default value was true. |
| isAscendingOrder | true means the order direction was ascending, otherwise, it was descending. Default value was true. |
| ascendingOrderLabel | label of the ascending order direction. |
| descendingOrderLabel | label of the descending order direction. |
