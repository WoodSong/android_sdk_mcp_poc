//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](index.md)/[FioriCollectionViewLine](-fiori-collection-view-line.md)

# FioriCollectionViewLine

[JVM]\

@Composable

fun [FioriCollectionViewLine](-fiori-collection-view-line.md)(modifier: Modifier = Modifier, header: @Composable() -&gt; Unit? = null, data: List&lt;[FioriCollectionViewData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-collection-view-data/index.md)&gt;, scrollable: Boolean = true, onClick: (Int, [FioriCollectionViewData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-collection-view-data/index.md)) -&gt; Unit? = null, footer: @Composable() -&gt; Unit? = null, styles: [FioriCollectionViewStyles](-fiori-collection-view-styles/index.md) = FioriCollectionViewDefault.styles(), colors: [FioriCollectionViewColors](-fiori-collection-view-colors/index.md) = FioriCollectionViewDefault.colors(), typography: [FioriCollectionViewTypography](-fiori-collection-view-typography/index.md) = FioriCollectionViewDefault.typography())

#### Parameters

JVM

| | |
|---|---|
| modifier | This is a Modifier object This function create line style collection view<br>The [FioriCollectionViewTestTags](-fiori-collection-view-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices. |
| header | Optional composable function to display as header |
| data | This is a list of FioriCollectionViewData |
| scrollable | This is a Boolean value that determines if the view should be scrollable or not |
| onClick | This is a lambda that takes an Int and a FioriCollectionViewData object as parameters and returns Unit |
| footer | Optional composable function to display as footer |
| styles | This is a FioriCollectionViewStyles object |
| colors | This is a FioriCollectionViewColors object |
| typography | This is a FioriCollectionViewTypography object |

[JVM]\

@Composable

fun [FioriCollectionViewLine](-fiori-collection-view-line.md)(modifier: Modifier = Modifier, label: String? = null, data: List&lt;[FioriCollectionViewData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-collection-view-data/index.md)&gt;, scrollable: Boolean = true, onClick: (Int, [FioriCollectionViewData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-collection-view-data/index.md)) -&gt; Unit? = null, footerButton: [FooterButton](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-footer-button/index.md)? = null, styles: [FioriCollectionViewStyles](-fiori-collection-view-styles/index.md) = FioriCollectionViewDefault.styles(), colors: [FioriCollectionViewColors](-fiori-collection-view-colors/index.md) = FioriCollectionViewDefault.colors(), typography: [FioriCollectionViewTypography](-fiori-collection-view-typography/index.md) = FioriCollectionViewDefault.typography())

This function create line style collection view

The [FioriCollectionViewTestTags](-fiori-collection-view-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | This is a Modifier object |
| label | This is the string display in the header of collection view |
| data | This is a list of FioriCollectionViewData |
| scrollable | This is a Boolean value that determines if the view should be scrollable or not |
| onClick | This is a lambda that takes an Int and a FioriCollectionViewData object as parameters and returns Unit |
| footerButton | This is an object that contains a String and a lambda that returns Unit |
| styles | This is a FioriCollectionViewStyles object |
| colors | This is a FioriCollectionViewColors object |
| typography | This is a FioriCollectionViewTypography object |
