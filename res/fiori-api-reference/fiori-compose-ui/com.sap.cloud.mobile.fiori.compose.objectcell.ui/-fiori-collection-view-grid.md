//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](index.md)/[FioriCollectionViewGrid](-fiori-collection-view-grid.md)

# FioriCollectionViewGrid

[JVM]\

@Composable

fun [FioriCollectionViewGrid](-fiori-collection-view-grid.md)(modifier: Modifier = Modifier, header: @Composable() -&gt; Unit, data: List&lt;[FioriCollectionViewData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-collection-view-data/index.md)&gt;, onClick: (Int, [FioriCollectionViewData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-collection-view-data/index.md)) -&gt; Unit? = null, styles: [FioriCollectionViewStyles](-fiori-collection-view-styles/index.md) = FioriCollectionViewDefault.styles(), colors: [FioriCollectionViewColors](-fiori-collection-view-colors/index.md) = FioriCollectionViewDefault.colors(), typography: [FioriCollectionViewTypography](-fiori-collection-view-typography/index.md) = FioriCollectionViewDefault.typography())

This composable displays a grid of FioriCollectionViewData objects

The [FioriCollectionViewTestTags](-fiori-collection-view-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| header | Optional composable function to display as header |
| data | This is a list of FioriCollectionViewData |
| modifier | This is a Modifier object |
| onClick | This is a lambda for onclick event handle |
| styles | This is a FioriCollectionViewStyles object |
| colors | This is a FioriCollectionViewColors object |
| typography | This is a FioriCollectionViewTypography object |

[JVM]\

@Composable

fun [FioriCollectionViewGrid](-fiori-collection-view-grid.md)(modifier: Modifier = Modifier, label: String? = null, data: List&lt;[FioriCollectionViewData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-collection-view-data/index.md)&gt;, onClick: (Int, [FioriCollectionViewData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-collection-view-data/index.md)) -&gt; Unit? = null, styles: [FioriCollectionViewStyles](-fiori-collection-view-styles/index.md) = FioriCollectionViewDefault.styles(), colors: [FioriCollectionViewColors](-fiori-collection-view-colors/index.md) = FioriCollectionViewDefault.colors(), typography: [FioriCollectionViewTypography](-fiori-collection-view-typography/index.md) = FioriCollectionViewDefault.typography())

This composable displays a grid of FioriCollectionViewData objects

The [FioriCollectionViewTestTags](-fiori-collection-view-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | This is a Modifier object |
| label | This is the string display in the header of collection view |
| data | This is a list of FioriCollectionViewData |
| onClick | This is a lambda for onclick event handle |
| styles | This is a FioriCollectionViewStyles object |
| colors | This is a FioriCollectionViewColors object |
| typography | This is a FioriCollectionViewTypography object |
