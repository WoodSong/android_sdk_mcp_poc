//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.ui](../index.md)/[FioriMultiSortValue](index.md)

# FioriMultiSortValue

open class [FioriMultiSortValue](index.md)(var sortCriteria: MutableList&lt;MutableState&lt;[FioriMultiSortData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-multi-sort-data/index.md)&gt;&gt;)

A class holding information about the sort criteria for [FioriMultiSort](../-fiori-multi-sort.md)

#### Parameters

JVM

| | |
|---|---|
| sortCriteria | mutable list of the mutable state of the [FioriMultiSortData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-multi-sort-data/index.md) |

## Constructors

| | |
|---|---|
| [FioriMultiSortValue](-fiori-multi-sort-value.md) | [JVM]<br>constructor(sortCriteria: MutableList&lt;MutableState&lt;[FioriMultiSortData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-multi-sort-data/index.md)&gt;&gt;) |

## Functions

| Name | Summary |
|---|---|
| [getSelectedSortCriteria](get-selected-sort-criteria.md) | [JVM]<br>open fun [getSelectedSortCriteria](get-selected-sort-criteria.md)(): List&lt;[FioriMultiSortData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-multi-sort-data/index.md)&gt;<br>Returns list of all selected sort criteria |
| [getSortCriteriaList](get-sort-criteria-list.md) | [JVM]<br>open fun [getSortCriteriaList](get-sort-criteria-list.md)(): List&lt;[FioriMultiSortData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-multi-sort-data/index.md)&gt;<br>Returns list of all sort criteria |
| [isSelectedEmpty](is-selected-empty.md) | [JVM]<br>open fun [isSelectedEmpty](is-selected-empty.md)(): Boolean<br>Checks if there is empty selected sort criteria |
| [onSelectedChange](on-selected-change.md) | [JVM]<br>open fun [onSelectedChange](on-selected-change.md)(sortData: [FioriMultiSortData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-multi-sort-data/index.md))<br>callback in which value was updated |

## Properties

| Name | Summary |
|---|---|
| [sortCriteria](sort-criteria.md) | [JVM]<br>var [sortCriteria](sort-criteria.md): MutableList&lt;MutableState&lt;[FioriMultiSortData](../../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-multi-sort-data/index.md)&gt;&gt; |
