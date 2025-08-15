//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.datatable.model](../index.md)/[FioriDataTableData](index.md)

# FioriDataTableData

data class [FioriDataTableData](index.md)(val columns: List&lt;[FioriDataTableColumnData](../-fiori-data-table-column-data/index.md)&gt; = listOf(), val counter: String? = null, val inCard: Boolean = false)

Data class that supplies the FioriDataTable with content and layout information to be displayed.

#### Parameters

JVM

| | |
|---|---|
| columns | : list of [FioriDataTableColumnData](../-fiori-data-table-column-data/index.md), defining the data for each column in the data table. |
| counter | : an optional String value to display on the bottom of the data table. |
| inCard | : a Boolean, to specify if the data table is displayed inside a card. By default, is false. |

## Constructors

| | |
|---|---|
| [FioriDataTableData](-fiori-data-table-data.md) | [JVM]<br>constructor(columns: List&lt;[FioriDataTableColumnData](../-fiori-data-table-column-data/index.md)&gt; = listOf(), counter: String? = null, inCard: Boolean = false) |

## Properties

| Name | Summary |
|---|---|
| [columns](columns.md) | [JVM]<br>val [columns](columns.md): List&lt;[FioriDataTableColumnData](../-fiori-data-table-column-data/index.md)&gt; |
| [counter](counter.md) | [JVM]<br>val [counter](counter.md): String? = null |
| [inCard](in-card.md) | [JVM]<br>val [inCard](in-card.md): Boolean = false |
