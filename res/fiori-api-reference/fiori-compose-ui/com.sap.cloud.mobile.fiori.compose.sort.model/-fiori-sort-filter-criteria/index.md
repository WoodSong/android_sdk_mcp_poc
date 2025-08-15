//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriSortFilterCriteria](index.md)

# FioriSortFilterCriteria

data class [FioriSortFilterCriteria](index.md)(val sortBy: [FioriSortCondition](../-fiori-sort-condition/index.md)?, val filters: List&lt;[FioriFilterCondition](../-fiori-filter-condition/index.md)&lt;*&gt;&gt;)

A model class that defines the sort and filter criteria.

#### Parameters

JVM

| | |
|---|---|
| sortBy | The sort condition by which the data should be sorted. |
| filters | A list of [FioriFilterCondition](../-fiori-filter-condition/index.md) objects that define the filters to be applied. |

## Constructors

| | |
|---|---|
| [FioriSortFilterCriteria](-fiori-sort-filter-criteria.md) | [JVM]<br>constructor(sortBy: [FioriSortCondition](../-fiori-sort-condition/index.md)?, filters: List&lt;[FioriFilterCondition](../-fiori-filter-condition/index.md)&lt;*&gt;&gt;) |

## Properties

| Name | Summary |
|---|---|
| [filters](filters.md) | [JVM]<br>val [filters](filters.md): List&lt;[FioriFilterCondition](../-fiori-filter-condition/index.md)&lt;*&gt;&gt; |
| [sortBy](sort-by.md) | [JVM]<br>val [sortBy](sort-by.md): [FioriSortCondition](../-fiori-sort-condition/index.md)? |
