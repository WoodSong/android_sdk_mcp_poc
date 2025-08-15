//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriMultiSortData](index.md)

# FioriMultiSortData

data class [FioriMultiSortData](index.md)(val id: String = UUID.randomUUID().toString(), var criterionLabel: String, var isSelected: Boolean = false, var isAscendingOrder: Boolean = true, var ascendingOrderLabel: String, var descendingOrderLabel: String) : Parcelable

Data class for the Fiori Multi-sort.

#### Parameters

JVM

| | |
|---|---|
| id | UUID for the sort order criterion. |
| criterionLabel | label of the sort order criterion. |
| isSelected | true means the criterion was selected for sorting. Default value was true. |
| isAscendingOrder | true means the order direction was ascending, otherwise, it was descending. Default value was true. |
| ascendingOrderLabel | label of the ascending order direction. |
| descendingOrderLabel | label of the descending order direction. |

## Constructors

| | |
|---|---|
| [FioriMultiSortData](-fiori-multi-sort-data.md) | [JVM]<br>constructor(id: String = UUID.randomUUID().toString(), criterionLabel: String, isSelected: Boolean = false, isAscendingOrder: Boolean = true, ascendingOrderLabel: String, descendingOrderLabel: String) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [ascendingOrderLabel](ascending-order-label.md) | [JVM]<br>var [ascendingOrderLabel](ascending-order-label.md): String |
| [criterionLabel](criterion-label.md) | [JVM]<br>var [criterionLabel](criterion-label.md): String |
| [descendingOrderLabel](descending-order-label.md) | [JVM]<br>var [descendingOrderLabel](descending-order-label.md): String |
| [id](id.md) | [JVM]<br>val [id](id.md): String |
| [isAscendingOrder](is-ascending-order.md) | [JVM]<br>var [isAscendingOrder](is-ascending-order.md): Boolean |
| [isSelected](is-selected.md) | [JVM]<br>var [isSelected](is-selected.md): Boolean |
