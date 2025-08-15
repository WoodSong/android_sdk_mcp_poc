//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.tag.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriTagsRowColors](-fiori-tags-row-colors/index.md) | [JVM]<br>@Stable<br>interface [FioriTagsRowColors](-fiori-tags-row-colors/index.md)<br>Colors used in parts of [FioriTagsRow](-fiori-tags-row.md) |
| [FioriTagsRowDefaults](-fiori-tags-row-defaults/index.md) | [JVM]<br>object [FioriTagsRowDefaults](-fiori-tags-row-defaults/index.md)<br>Object to hold defaults used by [FioriTagsRow](-fiori-tags-row.md) |
| [FioriTagsRowStyles](-fiori-tags-row-styles/index.md) | [JVM]<br>@Stable<br>interface [FioriTagsRowStyles](-fiori-tags-row-styles/index.md)<br>The styles used in parts of [FioriTagsRow](-fiori-tags-row.md) |
| [FioriTagsRowTestTags](-fiori-tags-row-test-tags/index.md) | [JVM]<br>class [FioriTagsRowTestTags](-fiori-tags-row-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriTagsRow](-fiori-tags-row.md). |
| [FioriTagsRowTestTagsManager](-fiori-tags-row-test-tags-manager/index.md) | [JVM]<br>class [FioriTagsRowTestTagsManager](-fiori-tags-row-test-tags-manager/index.md)(val tags: [FioriTagsRowTestTags](-fiori-tags-row-test-tags/index.md) = FioriTagsRowTestTags.Builder().build())<br>Manages the test tags for the [FioriTagsRow](-fiori-tags-row.md). |
| [FioriTagsRowTextStyles](-fiori-tags-row-text-styles/index.md) | [JVM]<br>@Stable<br>interface [FioriTagsRowTextStyles](-fiori-tags-row-text-styles/index.md)<br>Text styles used in parts of [FioriTagsRow](-fiori-tags-row.md) |

## Functions

| Name | Summary |
|---|---|
| [FioriTagsRow](-fiori-tags-row.md) | [JVM]<br>@Composable<br>fun [FioriTagsRow](-fiori-tags-row.md)(modifier: Modifier = Modifier, tags: List&lt;[FioriTagData](../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;, shape: Shape = RoundedCornerShape(CORNER_SIZE_TAGS_ROW), textStyles: [FioriTagsRowTextStyles](-fiori-tags-row-text-styles/index.md) = FioriTagsRowDefaults.textStyles(), styles: [FioriTagsRowStyles](-fiori-tags-row-styles/index.md) = FioriTagsRowDefaults.styles(), height: MutableState&lt;Dp&gt; = mutableStateOf(0.dp))<br>@Composable<br>fun [~~FioriTagsRow~~](-fiori-tags-row.md)(modifier: Modifier = Modifier, tags: List&lt;[FioriTagData](../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;, shape: Shape = RoundedCornerShape(CORNER_SIZE_TAGS_ROW), colors: [FioriTagsRowColors](-fiori-tags-row-colors/index.md) = FioriTagsRowDefaults.colors(), textStyles: [FioriTagsRowTextStyles](-fiori-tags-row-text-styles/index.md) = FioriTagsRowDefaults.textStyles(), styles: [FioriTagsRowStyles](-fiori-tags-row-styles/index.md) = FioriTagsRowDefaults.styles(), height: MutableState&lt;Dp&gt; = mutableStateOf(0.dp))<br>A row that contains multiple tags. If the width of the tags exceeds the maximum width of the outer container, then the tags will wrap onto multiple lines.<br>[JVM]<br>@Composable<br>fun [FioriTagsRow](-fiori-tags-row.md)(modifier: Modifier = Modifier, tags: List&lt;[FioriTagData](../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;, softWrap: Boolean, shape: Shape = RoundedCornerShape(CORNER_SIZE_TAGS_ROW), textStyles: [FioriTagsRowTextStyles](-fiori-tags-row-text-styles/index.md) = FioriTagsRowDefaults.textStyles(), styles: [FioriTagsRowStyles](-fiori-tags-row-styles/index.md) = FioriTagsRowDefaults.styles(), height: MutableState&lt;Dp&gt; = mutableStateOf(0.dp))<br>A row that contains multiple tags. |

## Properties

| Name | Summary |
|---|---|
| [CORNER_SIZE_TAGS_ROW](-c-o-r-n-e-r_-s-i-z-e_-t-a-g-s_-r-o-w.md) | [JVM]<br>val [CORNER_SIZE_TAGS_ROW](-c-o-r-n-e-r_-s-i-z-e_-t-a-g-s_-r-o-w.md): Dp |
| [LocalFioriTagsRowTestTagsManager](-local-fiori-tags-row-test-tags-manager.md) | [JVM]<br>val [LocalFioriTagsRowTestTagsManager](-local-fiori-tags-row-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriTagsRowTestTagsManager](-fiori-tags-row-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriTagsRowTestTagsManager](-fiori-tags-row-test-tags-manager/index.md). |
