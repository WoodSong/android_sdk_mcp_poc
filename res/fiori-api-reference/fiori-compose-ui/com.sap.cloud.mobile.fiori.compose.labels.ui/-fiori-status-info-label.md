//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.labels.ui](index.md)/[FioriStatusInfoLabel](-fiori-status-info-label.md)

# FioriStatusInfoLabel

[JVM]\

@Composable

fun [FioriStatusInfoLabel](-fiori-status-info-label.md)(data: [FioriStatusInfoLabelData](../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md), colors: [FioriLabelColors](-fiori-label-colors/index.md) = FioriLabelDefaults.colors(), textStyles: [FioriLabelTextStyles](-fiori-label-text-styles/index.md) = FioriLabelDefaults.textStyles(), styles: [FioriLabelStyles](-fiori-label-styles/index.md) = FioriLabelDefaults.styles(), nowrap: Boolean = true, maxLines: Int = 2, modifier: Modifier = Modifier)

Status and Info Label component

The [FioriStatusInfoLabelTestTags](-fiori-status-info-label-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| data | a [FioriStatusInfoLabelData](../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md) object supplying both content and layout information |
| colors | a [FioriLabelColors](-fiori-label-colors/index.md) object that defines the colors of subcomponents in FioriStatusInfoLabel |
| textStyles | a [FioriLabelTextStyles](-fiori-label-text-styles/index.md) object that defines the text styles in FioriStatusInfoLabel |
| styles | a [FioriLabelStyles](-fiori-label-styles/index.md) object that defines the layout parameters such as size, spacing, alignment. |
| nowrap | a Boolean determining if the label row can be wrapped into next line. Default is true meaning no wrapping is allowed. |
| maxLines | an Int determining how many lines a label row can display if wrapping is allowed. If nowrap = true, this value has no effect on the layout. |
| modifier | a Modifier object. |
