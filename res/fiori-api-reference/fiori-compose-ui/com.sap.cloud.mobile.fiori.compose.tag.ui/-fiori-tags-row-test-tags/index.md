//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.tag.ui](../index.md)/[FioriTagsRowTestTags](index.md)

# FioriTagsRowTestTags

class [FioriTagsRowTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriTagsRow](../-fiori-tags-row.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriTagsRowTestTags.TAG_TEXT,
useUnmergedTree = FioriTagsRowTestTags.isUseUnmergedTree(FioriTagsRowTestTags::tagTextTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriTagsRowTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.tagTextTag,
useUnmergedTree = FioriTagsRowTestTags.isUseUnmergedTree(FioriTagsRowTestTags::tagTextTag))
```

The default instance of [FioriTagsRowTestTags](index.md) was managed by [FioriTagsRowTestTagsManager](../-fiori-tags-row-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriTagsRowTestTags](index.md), to the Composition Local context [LocalFioriTagsRowTestTagsManager](../-local-fiori-tags-row-test-tags-manager.md) For example,

```kotlin
val newTags = FioriTagsRowTestTags.Builder().set(FioriTagsRowTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriTagsRowTestTagsManager provides FioriTagsRowTestTagsManager(newTags)) {
  // Composable Fiori Tags Row here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriTagsRowTestTagsManager](../-fiori-tags-row-test-tags-manager/index.md) |
| [LocalFioriTagsRowTestTagsManager](../-local-fiori-tags-row-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriTagsRowTestTags](index.md)&gt; <br>Builder class for constructing [FioriTagsRowTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [containerTag](container-tag.md) | [JVM]<br>val [containerTag](container-tag.md): String<br>the test tag for a FlowRow for 'softWrap' [FioriTagsRow](../-fiori-tags-row.md) or Row component used internally as the container to display all row tags. The default value is [TAG_CONTAINER](-companion/-t-a-g_-c-o-n-t-a-i-n-e-r.md). This value will be ignored if a test tag specify with the Modifier for [FioriTagsRow](../-fiori-tags-row.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [tagTextTag](tag-text-tag.md) | [JVM]<br>val [tagTextTag](tag-text-tag.md): String<br>the test tag for a Text component that represents the tag's text. The default value is [TAG_TEXT](-companion/-t-a-g_-t-e-x-t.md). There will be multiple semantics node found with this tag. So, you might need use 'onAllNodesWithTag' to find the semantics node. |
