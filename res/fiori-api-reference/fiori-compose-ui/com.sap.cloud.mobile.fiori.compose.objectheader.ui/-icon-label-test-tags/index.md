//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectheader.ui](../index.md)/[IconLabelTestTags](index.md)

# IconLabelTestTags

class [IconLabelTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [LabelItem](../-label-item.md)，[StatusIconLabel](../-status-icon-label.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(IconLabelTestTags.TAG_LABEL,
useUnmergedTree = IconLabelTestTags.isUseUnmergedTree(IconLabelTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = IconLabelTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = IconLabelTestTags.isUseUnmergedTree(IconLabelTestTags::labelTag))
```

The default instance of [IconLabelTestTags](index.md) was managed by [IconLabelTestTagsManager](../-icon-label-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [IconLabelTestTags](index.md), to the Composition Local context [LocalIconLabelTestTagsManager](../-local-icon-label-test-tags-manager.md) For example,

```kotlin
val newTags = IconLabelTestTags.Builder().set(IconLabelTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalIconLabelTestTagsManager provides IconLabelTestTagsManager(newTags)) {
  // Composable Icon Label component here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [IconLabelTestTagsManager](../-icon-label-test-tags-manager/index.md) |
| [LocalIconLabelTestTagsManager](../-local-icon-label-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[IconLabelTestTags](index.md)&gt; <br>Builder class for constructing [IconLabelTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [labelIconTag](label-icon-tag.md) | [JVM]<br>val [labelIconTag](label-icon-tag.md): String<br>the test tag for an Icon component that represents the label icon. The default value is [TAG_LABEL_ICON](-companion/-t-a-g_-l-a-b-e-l_-i-c-o-n.md). |
| [labelTag](label-tag.md) | [JVM]<br>val [labelTag](label-tag.md): String<br>the test tag for a Text component that represents the label. The default value is [TAG_LABEL](-companion/-t-a-g_-l-a-b-e-l.md). |
