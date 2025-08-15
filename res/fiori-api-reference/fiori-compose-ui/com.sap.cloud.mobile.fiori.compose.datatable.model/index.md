//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.datatable.model](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriDataTableColumnData](-fiori-data-table-column-data/index.md) | [JVM]<br>data class [FioriDataTableColumnData](-fiori-data-table-column-data/index.md)(val items: List&lt;[FioriDataTableItemData](-fiori-data-table-item-data/index.md)&gt; = listOf(), val header: String? = null, val alignment: Alignment.Horizontal? = null)<br>Data class supplying data for a column inside the FioriDataTable |
| [FioriDataTableData](-fiori-data-table-data/index.md) | [JVM]<br>data class [FioriDataTableData](-fiori-data-table-data/index.md)(val columns: List&lt;[FioriDataTableColumnData](-fiori-data-table-column-data/index.md)&gt; = listOf(), val counter: String? = null, val inCard: Boolean = false)<br>Data class that supplies the FioriDataTable with content and layout information to be displayed. |
| [FioriDataTableIconType](-fiori-data-table-icon-type/index.md) | [JVM]<br>enum [FioriDataTableIconType](-fiori-data-table-icon-type/index.md) : Enum&lt;[FioriDataTableIconType](-fiori-data-table-icon-type/index.md)&gt; |
| [FioriDataTableItemData](-fiori-data-table-item-data/index.md) | [JVM]<br>data class [FioriDataTableItemData](-fiori-data-table-item-data/index.md)(val label: String? = null, val iconType: [FioriDataTableIconType](-fiori-data-table-icon-type/index.md) = FioriDataTableIconType.ICON, val icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val thumbnail: [FioriImageThumbnail](../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-thumbnail/index.md)? = null, val color: [FioriSemanticColors](../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, val isIconAtStart: Boolean = true)<br>Data class supplying data for a cell inside the FioriDataTable |
