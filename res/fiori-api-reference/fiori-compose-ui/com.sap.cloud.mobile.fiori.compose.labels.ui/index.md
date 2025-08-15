//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.labels.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriLabelColors](-fiori-label-colors/index.md) | [JVM]<br>interface [FioriLabelColors](-fiori-label-colors/index.md) |
| [FioriLabelDefaults](-fiori-label-defaults/index.md) | [JVM]<br>object [FioriLabelDefaults](-fiori-label-defaults/index.md) |
| [FioriLabelStyles](-fiori-label-styles/index.md) | [JVM]<br>interface [FioriLabelStyles](-fiori-label-styles/index.md) |
| [FioriLabelTextStyles](-fiori-label-text-styles/index.md) | [JVM]<br>interface [FioriLabelTextStyles](-fiori-label-text-styles/index.md) |
| [FioriStatusInfoLabelTestTags](-fiori-status-info-label-test-tags/index.md) | [JVM]<br>class [FioriStatusInfoLabelTestTags](-fiori-status-info-label-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriStatusInfoLabel](-fiori-status-info-label.md). |
| [FioriStatusInfoLabelTestTagsManager](-fiori-status-info-label-test-tags-manager/index.md) | [JVM]<br>class [FioriStatusInfoLabelTestTagsManager](-fiori-status-info-label-test-tags-manager/index.md)(val tags: [FioriStatusInfoLabelTestTags](-fiori-status-info-label-test-tags/index.md) = FioriStatusInfoLabelTestTags.Builder().build())<br>Manages the test tags for the [FioriStatusInfoLabel](-fiori-status-info-label.md). |

## Functions

| Name | Summary |
|---|---|
| [FioriLabelIcon](-fiori-label-icon.md) | [JVM]<br>@Composable<br>fun [FioriLabelIcon](-fiori-label-icon.md)(data: [FioriLabelItemData](../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-item-data/index.md), color: Color, styles: [FioriLabelStyles](-fiori-label-styles/index.md) = FioriLabelDefaults.styles())<br>The [FioriStatusInfoLabelTestTags](-fiori-status-info-label-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices. |
| [FioriLabelSeparator](-fiori-label-separator.md) | [JVM]<br>@Composable<br>fun [FioriLabelSeparator](-fiori-label-separator.md)(separator: String = stringResource(id = R.string.middle_dot), color: Color = FioriLabelDefaults.colors().separatorColor().value, textStyle: TextStyle = FioriLabelDefaults.textStyles().separatorTextStyle().value, spacing: Dp = FioriLabelDefaults.styles().betweenLabelSpacingWithDot().value)<br>The [FioriStatusInfoLabelTestTags](-fiori-status-info-label-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices. |
| [FioriStatusInfoLabel](-fiori-status-info-label.md) | [JVM]<br>@Composable<br>fun [FioriStatusInfoLabel](-fiori-status-info-label.md)(data: [FioriStatusInfoLabelData](../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md), colors: [FioriLabelColors](-fiori-label-colors/index.md) = FioriLabelDefaults.colors(), textStyles: [FioriLabelTextStyles](-fiori-label-text-styles/index.md) = FioriLabelDefaults.textStyles(), styles: [FioriLabelStyles](-fiori-label-styles/index.md) = FioriLabelDefaults.styles(), nowrap: Boolean = true, maxLines: Int = 2, modifier: Modifier = Modifier)<br>Status and Info Label component |
| [FioriStatusInfoLabelItem](-fiori-status-info-label-item.md) | [JVM]<br>@Composable<br>fun [FioriStatusInfoLabelItem](-fiori-status-info-label-item.md)(data: [FioriLabelItemData](../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-item-data/index.md), colors: [FioriLabelColors](-fiori-label-colors/index.md) = FioriLabelDefaults.colors(), textStyles: [FioriLabelTextStyles](-fiori-label-text-styles/index.md) = FioriLabelDefaults.textStyles(), styles: [FioriLabelStyles](-fiori-label-styles/index.md) = FioriLabelDefaults.styles())<br>The [FioriStatusInfoLabelTestTags](-fiori-status-info-label-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices. |

## Properties

| Name | Summary |
|---|---|
| [LABEL_ITEM_TEST_TAG](-l-a-b-e-l_-i-t-e-m_-t-e-s-t_-t-a-g.md) | [JVM]<br>val [~~LABEL_ITEM_TEST_TAG~~](-l-a-b-e-l_-i-t-e-m_-t-e-s-t_-t-a-g.md): String |
| [listOfLabelItems](list-of-label-items.md) | [JVM]<br>val [listOfLabelItems](list-of-label-items.md): List&lt;[FioriLabelItemData](../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-item-data/index.md)&gt; |
| [LocalFioriStatusInfoLabelTestTagsManager](-local-fiori-status-info-label-test-tags-manager.md) | [JVM]<br>val [LocalFioriStatusInfoLabelTestTagsManager](-local-fiori-status-info-label-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriStatusInfoLabelTestTagsManager](-fiori-status-info-label-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriStatusInfoLabelTestTagsManager](-fiori-status-info-label-test-tags-manager/index.md). |
| [MIDDLE_DOT_TAG](-m-i-d-d-l-e_-d-o-t_-t-a-g.md) | [JVM]<br>val [~~MIDDLE_DOT_TAG~~](-m-i-d-d-l-e_-d-o-t_-t-a-g.md): String |
| [previewData](preview-data.md) | [JVM]<br>val [previewData](preview-data.md): [FioriStatusInfoLabelData](../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md) |
| [previewDataColumn](preview-data-column.md) | [JVM]<br>val [previewDataColumn](preview-data-column.md): [FioriStatusInfoLabelData](../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md) |
| [previewDataNoSeparator](preview-data-no-separator.md) | [JVM]<br>val [previewDataNoSeparator](preview-data-no-separator.md): [FioriStatusInfoLabelData](../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md) |
