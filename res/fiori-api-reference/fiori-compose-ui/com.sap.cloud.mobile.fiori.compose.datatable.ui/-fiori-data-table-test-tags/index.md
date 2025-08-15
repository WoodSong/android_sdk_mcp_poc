//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.datatable.ui](../index.md)/[FioriDataTableTestTags](index.md)

# FioriDataTableTestTags

class [FioriDataTableTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriDataTable](../-fiori-data-table.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriDataTableTestTags.TAG_CONTAINER,
useUnmergedTree = FioriDataTableTestTags.isUseUnmergedTree(FioriDataTableTestTags::containerTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriDataTableTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.containerTag,
useUnmergedTree = FioriDataTableTestTags.isUseUnmergedTree(FioriDataTableTestTags::containerTag))
```

If you are using a drawable resource for an icon or image display, the drawable resource ID can be found using the property [DrawableId](../../com.sap.cloud.mobile.fiori.compose.common/-drawable-id.md) in the configuration of the semantic node identified by the related test tag. For example,

```kotlin
fun SemanticsNodeInteraction.assertDrawableIdEquals(
    drawableResId: Int
): SemanticsNodeInteraction = assert(hasDrawableIdExactly(drawableResId))

fun hasDrawableIdExactly(drawableResId: Int): SemanticsMatcher {
    return SemanticsMatcher("miss the expected drawableId exactly $drawableResId") { node ->
        val actualDrawableId = node.config.getOrNull(DrawableId)
        actualDrawableId == drawableResId
    }
}

composeTestRule.onAllNodesWithTag(TAG_ITEM_ICON, isUseUnmergedTree(FioriDataTableTestTags::tableItemIconTag))
[0].assertDrawableIdEquals(R.drawable.ic_sap_icon_accept)
```

The default instance of [FioriDataTableTestTags](index.md) was managed by [FioriDataTableTestTagsManager](../-fiori-data-table-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriDataTableTestTags](index.md), to the Composition Local context [LocalFioriDataTableTestTagsManager](../-local-fiori-data-table-test-tags-manager.md) For example,

```kotlin
val newTags = FioriDataTableTestTags.Builder().set(FioriDataTableTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriDataTableTestTagsManager provides FioriDataTableTestTagsManager(newTags)) {
  // Composable Fiori Data Table here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriDataTableTestTagsManager](../-fiori-data-table-test-tags-manager/index.md) |
| [LocalFioriDataTableTestTagsManager](../-local-fiori-data-table-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriDataTableTestTags](index.md)&gt; <br>Builder class for constructing [FioriDataTableTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [columnHeaderTag](column-header-tag.md) | [JVM]<br>val [columnHeaderTag](column-header-tag.md): String<br>the test tag for a Text component that presents the header for each column in the [FioriDataTable](../-fiori-data-table.md). The default value is [TAG_COL_HEADER](-companion/-t-a-g_-c-o-l_-h-e-a-d-e-r.md). An index starting from zero is appended to the tag according to the items value in [FioriDataTableColumnData](../../com.sap.cloud.mobile.fiori.compose.datatable.model/-fiori-data-table-column-data/index.md). For example, TAG_COL_HEADER.plus(0) was for the header text in the first column. |
| [containerTag](container-tag.md) | [JVM]<br>val [containerTag](container-tag.md): String<br>the test tag for a Column component is used as the container for [FioriDataTable](../-fiori-data-table.md). The column's semantic node was set with 'mergeDescendants=true' and contains the content description. The default value is [TAG_CONTAINER](-companion/-t-a-g_-c-o-n-t-a-i-n-e-r.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [tableCounterTag](table-counter-tag.md) | [JVM]<br>val [tableCounterTag](table-counter-tag.md): String<br>the test tag for a Text component that represents table count with [DataTableCounterInCard](../-data-table-counter-in-card.md). The default value is [TAG_COUNTER](-companion/-t-a-g_-c-o-u-n-t-e-r.md). |
| [tableItemIconTag](table-item-icon-tag.md) | [JVM]<br>val [tableItemIconTag](table-item-icon-tag.md): String<br>the test tag for an Icon or Image components that represents the table's item icon. The default value is [TAG_ITEM_ICON](-companion/-t-a-g_-i-t-e-m_-i-c-o-n.md). There may be multiple semantic nodes with this tag. So, the method 'onAllNodesWithTag' should be used to find semantic node. |
| [tableItemTextTag](table-item-text-tag.md) | [JVM]<br>val [tableItemTextTag](table-item-text-tag.md): String<br>the test tag for a Text component that represents table's item text. The default value is [TAG_ITEM_TEXT](-companion/-t-a-g_-i-t-e-m_-t-e-x-t.md). There may be multiple semantic nodes with this tag. So, the method 'onAllNodesWithTag' should be used to find semantic node. |
