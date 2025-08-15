//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.section](../index.md)/[SectionHeaderFooterTestTags](index.md)

# SectionHeaderFooterTestTags

class [SectionHeaderFooterTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [SectionHeaderFooter](../-section-header-footer.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(SectionHeaderFooterTestTags.TAG_TEXT,
useUnmergedTree = SectionHeaderFooterTestTags.isUseUnmergedTree(SectionHeaderFooterTestTags::textTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = SectionHeaderFooterTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.textTag,
useUnmergedTree = SectionHeaderFooterTestTags.isUseUnmergedTree(SectionHeaderFooterTestTags::textTag))
```

The default instance of [SectionHeaderFooterTestTags](index.md) was managed by [SectionHeaderFooterTestTagsManager](../-section-header-footer-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [SectionHeaderFooterTestTags](index.md), to the Composition Local context [LocalSectionHeaderFooterTestTagsManager](../-local-section-header-footer-test-tags-manager.md) For example,

```kotlin
val newTags = SectionHeaderFooterTestTags.Builder().set(SectionHeaderFooterTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalSectionHeaderFooterTestTagsManager provides SectionHeaderFooterTestTagsManager(newTags)) {
  // Composable Section Header Footer  here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [SectionHeaderFooterTestTagsManager](../-section-header-footer-test-tags-manager/index.md) |
| [LocalSectionHeaderFooterTestTagsManager](../-local-section-header-footer-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[SectionHeaderFooterTestTags](index.md)&gt; <br>Builder class for constructing [SectionHeaderFooterTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [textTag](text-tag.md) | [JVM]<br>val [textTag](text-tag.md): String<br>the test tag for a Text component that represents the text for [SectionHeaderFooter](../-section-header-footer.md). The default value is [TAG_TEXT](-companion/-t-a-g_-t-e-x-t.md). |
