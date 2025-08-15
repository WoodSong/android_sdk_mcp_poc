//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.keyvaluecell.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriKeyValueCellColor](-fiori-key-value-cell-color/index.md) | [JVM]<br>interface [FioriKeyValueCellColor](-fiori-key-value-cell-color/index.md) |
| [FioriKeyValueCellDefaults](-fiori-key-value-cell-defaults/index.md) | [JVM]<br>object [FioriKeyValueCellDefaults](-fiori-key-value-cell-defaults/index.md) |
| [FioriKeyValueCellTestTags](-fiori-key-value-cell-test-tags/index.md) | [JVM]<br>class [FioriKeyValueCellTestTags](-fiori-key-value-cell-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriKeyValueCell](-fiori-key-value-cell.md). |
| [FioriKeyValueCellTestTagsManager](-fiori-key-value-cell-test-tags-manager/index.md) | [JVM]<br>class [FioriKeyValueCellTestTagsManager](-fiori-key-value-cell-test-tags-manager/index.md)(val tags: [FioriKeyValueCellTestTags](-fiori-key-value-cell-test-tags/index.md) = FioriKeyValueCellTestTags.Builder().build())<br>Manages the test tags for the [FioriKeyValueCell](-fiori-key-value-cell.md), [ActionableKeyValueCell](-actionable-key-value-cell.md) and [ExpandableKeyValueCell](-expandable-key-value-cell.md) |
| [FioriKeyValueCellTypography](-fiori-key-value-cell-typography/index.md) | [JVM]<br>interface [FioriKeyValueCellTypography](-fiori-key-value-cell-typography/index.md) |

## Functions

| Name | Summary |
|---|---|
| [ActionableKeyValueCell](-actionable-key-value-cell.md) | [JVM]<br>@Composable<br>fun [ActionableKeyValueCell](-actionable-key-value-cell.md)(modifier: Modifier = Modifier, content: [FioriKeyValueCellContent](../com.sap.cloud.mobile.fiori.compose.keyvaluecell.model/-fiori-key-value-cell-content/index.md), maxKeyLines: Int = 1, noPadding: Boolean = false, typography: [FioriKeyValueCellTypography](-fiori-key-value-cell-typography/index.md) = FioriKeyValueCellDefaults.typography(         valueStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody1             .copy(                 color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4,                 lineHeight = valueLineHeight             )     ), onActionPerformed: () -&gt; Unit)<br>Actionable cell that user can assign action to be performed |
| [ExpandableKeyValueCell](-expandable-key-value-cell.md) | [JVM]<br>@Composable<br>fun [ExpandableKeyValueCell](-expandable-key-value-cell.md)(modifier: Modifier = Modifier, content: [FioriKeyValueCellContent](../com.sap.cloud.mobile.fiori.compose.keyvaluecell.model/-fiori-key-value-cell-content/index.md), expanded: Boolean = false, maxKeyLines: Int = 1, maxLines: Int = 6, noPadding: Boolean = false, color: [FioriKeyValueCellColor](-fiori-key-value-cell-color/index.md) = FioriKeyValueCellDefaults.color(), typography: [FioriKeyValueCellTypography](-fiori-key-value-cell-typography/index.md) = FioriKeyValueCellDefaults.typography(), onExpandingStateChange: (Boolean) -&gt; Unit = {})<br>Cell that will be clipped if value content overflows the limited line |
| [FioriKeyValueCell](-fiori-key-value-cell.md) | [JVM]<br>@Composable<br>fun [FioriKeyValueCell](-fiori-key-value-cell.md)(modifier: Modifier = Modifier, content: [FioriKeyValueCellContent](../com.sap.cloud.mobile.fiori.compose.keyvaluecell.model/-fiori-key-value-cell-content/index.md), maxKeyLines: Int = 1, noPadding: Boolean = false, typography: [FioriKeyValueCellTypography](-fiori-key-value-cell-typography/index.md) = FioriKeyValueCellDefaults.typography(), maxValueLines: Int = Int.MAX_VALUE, keyOverflow: TextOverflow = TextOverflow.Clip, valueOverflow: TextOverflow = TextOverflow.Ellipsis)<br>Key-Value pair that to be displayed in a cell |

## Properties

| Name | Summary |
|---|---|
| [LocalFioriKeyValueCellTestTagsManager](-local-fiori-key-value-cell-test-tags-manager.md) | [JVM]<br>val [LocalFioriKeyValueCellTestTagsManager](-local-fiori-key-value-cell-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriKeyValueCellTestTagsManager](-fiori-key-value-cell-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriKeyValueCellTestTagsManager](-fiori-key-value-cell-test-tags-manager/index.md). |
