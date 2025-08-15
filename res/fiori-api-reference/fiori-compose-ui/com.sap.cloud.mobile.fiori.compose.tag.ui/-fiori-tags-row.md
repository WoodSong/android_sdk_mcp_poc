//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.tag.ui](index.md)/[FioriTagsRow](-fiori-tags-row.md)

# FioriTagsRow

[JVM]\

@Composable

fun [FioriTagsRow](-fiori-tags-row.md)(modifier: Modifier = Modifier, tags: List&lt;[FioriTagData](../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;, shape: Shape = RoundedCornerShape(CORNER_SIZE_TAGS_ROW), textStyles: [FioriTagsRowTextStyles](-fiori-tags-row-text-styles/index.md) = FioriTagsRowDefaults.textStyles(), styles: [FioriTagsRowStyles](-fiori-tags-row-styles/index.md) = FioriTagsRowDefaults.styles(), height: MutableState&lt;Dp&gt; = mutableStateOf(0.dp))

A row that contains multiple tags. If the width of the tags exceeds the maximum width of the outer container, then the tags will wrap onto multiple lines.

The [FioriTagsRow](-fiori-tags-row.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier for the TagsRow. |
| tags | A list of [FioriTagData](../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md) to be shown in the row. |
| shape | Use [shape](-fiori-tags-row.md) to define the shape of the tag. |
| textStyles | Use [textStyles](-fiori-tags-row.md) to customize the text styles of [FioriTagsRow](-fiori-tags-row.md). |
| styles | Use [styles](-fiori-tags-row.md) to customize the styles of [FioriTagsRow](-fiori-tags-row.md). |
| height | Use [height](-fiori-tags-row.md) to get the bottom line offset of the tag. |

[JVM]\

@Composable

fun [FioriTagsRow](-fiori-tags-row.md)(modifier: Modifier = Modifier, tags: List&lt;[FioriTagData](../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;, softWrap: Boolean, shape: Shape = RoundedCornerShape(CORNER_SIZE_TAGS_ROW), textStyles: [FioriTagsRowTextStyles](-fiori-tags-row-text-styles/index.md) = FioriTagsRowDefaults.textStyles(), styles: [FioriTagsRowStyles](-fiori-tags-row-styles/index.md) = FioriTagsRowDefaults.styles(), height: MutableState&lt;Dp&gt; = mutableStateOf(0.dp))

A row that contains multiple tags.

The [FioriTagsRow](-fiori-tags-row.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier for the TagsRow. |
| tags | A list of [FioriTagData](../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md) to be shown in the row. |
| softWrap | Determines whether the tags should wrap over multiple lines. If true, the tags will be wrapped onto multiple lines; if false, all tags will be displayed in a single line. |
| shape | Use [shape](-fiori-tags-row.md) to define the shape of the tag. |
| textStyles | Use [textStyles](-fiori-tags-row.md) to customize the text styles of [FioriTagsRow](-fiori-tags-row.md). |
| styles | Use [styles](-fiori-tags-row.md) to customize the styles of [FioriTagsRow](-fiori-tags-row.md). |
| height | Use [height](-fiori-tags-row.md) to get the bottom line offset of the tag. |

[JVM]\

@Composable

fun [~~FioriTagsRow~~](-fiori-tags-row.md)(modifier: Modifier = Modifier, tags: List&lt;[FioriTagData](../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;, shape: Shape = RoundedCornerShape(CORNER_SIZE_TAGS_ROW), colors: [FioriTagsRowColors](-fiori-tags-row-colors/index.md) = FioriTagsRowDefaults.colors(), textStyles: [FioriTagsRowTextStyles](-fiori-tags-row-text-styles/index.md) = FioriTagsRowDefaults.textStyles(), styles: [FioriTagsRowStyles](-fiori-tags-row-styles/index.md) = FioriTagsRowDefaults.styles(), height: MutableState&lt;Dp&gt; = mutableStateOf(0.dp))

---

### Deprecated (with error)

The `colors` param is deprecated. Please use MaterialTheme to customize Accent colors.

#### Replace with

```kotlin
FioriTagsRow(modifier = modifier, tags = tags, shape = shape, textStyles = textStyles, styles = styles, height = height)
```
---

A row that contains multiple tags. If the width of the tags exceeds the maximum width of the outer container, then the tags will wrap onto multiple lines.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier for the TagsRow. |
| tags | A list of [FioriTagData](../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md) to be shown in the row. |
| shape | Use [shape](-fiori-tags-row.md) to define the shape of the tag. |
| colors | Use [colors](-fiori-tags-row.md) to customize the colors of [FioriTagsRow](-fiori-tags-row.md). |
| textStyles | Use [textStyles](-fiori-tags-row.md) to customize the text styles of [FioriTagsRow](-fiori-tags-row.md). |
| styles | Use [styles](-fiori-tags-row.md) to customize the styles of [FioriTagsRow](-fiori-tags-row.md). |
| height | Use [height](-fiori-tags-row.md) to get the bottom line offset of the tag. |
