//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.keyvaluecell.ui](../index.md)/[FioriKeyValueCellTestTags](index.md)

# FioriKeyValueCellTestTags

class [FioriKeyValueCellTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriKeyValueCell](../-fiori-key-value-cell.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriKeyValueCellTestTags.TAG_KEY,
useUnmergedTree = FioriKeyValueCellTestTags.isUseUnmergedTree(FioriKeyValueCellTestTags::keyTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriKeyValueCellTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.keyTag,
useUnmergedTree = FioriKeyValueCellTestTags.isUseUnmergedTree(FioriKeyValueCellTestTags::keyTag))
```

The default instance of [FioriKeyValueCellTestTags](index.md) was managed by [FioriKeyValueCellTestTagsManager](../-fiori-key-value-cell-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriKeyValueCellTestTags](index.md), to the Composition Local context [LocalFioriKeyValueCellTestTagsManager](../-local-fiori-key-value-cell-test-tags-manager.md) For example,

```kotlin
val newTags = FioriKeyValueCellTestTags.Builder().set(FioriKeyValueCellTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriKeyValueCellTestTagsManager provides FioriKeyValueCellTestTagsManager(newTags)) {
  // Composable Fiori KeyValueCell here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriKeyValueCellTestTagsManager](../-fiori-key-value-cell-test-tags-manager/index.md) |
| [LocalFioriKeyValueCellTestTagsManager](../-local-fiori-key-value-cell-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriKeyValueCellTestTags](index.md)&gt; <br>Builder class for constructing [FioriKeyValueCellTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [containerTags](container-tags.md) | [JVM]<br>val [containerTags](container-tags.md): String<br>he test tag for a Column component that represents the container for [FioriKeyValueCell](../-fiori-key-value-cell.md), [ActionableKeyValueCell](../-actionable-key-value-cell.md) and [ExpandableKeyValueCell](../-expandable-key-value-cell.md). The default value is [TAG_CONTAINER](-companion/-t-a-g_-c-o-n-t-a-i-n-e-r.md). It will be ignored if you pass the test tag via the Modifier for [FioriKeyValueCell](../-fiori-key-value-cell.md), [ActionableKeyValueCell](../-actionable-key-value-cell.md) and [ExpandableKeyValueCell](../-expandable-key-value-cell.md). |
| [iconButtonTags](icon-button-tags.md) | [JVM]<br>val [iconButtonTags](icon-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for an IconButton was used in [ExpandableKeyValueCell](../-expandable-key-value-cell.md). The default identifier for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) is [ID_ICON_BUTTON](-companion/-i-d_-i-c-o-n_-b-u-t-t-o-n.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [keyTag](key-tag.md) | [JVM]<br>val [keyTag](key-tag.md): String<br>the test tag for a Text component that represents the text of key for [FioriKeyValueCell](../-fiori-key-value-cell.md), [ActionableKeyValueCell](../-actionable-key-value-cell.md) and [ExpandableKeyValueCell](../-expandable-key-value-cell.md). The default value is [TAG_KEY](-companion/-t-a-g_-k-e-y.md). |
| [valueTag](value-tag.md) | [JVM]<br>val [valueTag](value-tag.md): String<br>the test tag for a Text component that represents the text of value for [FioriKeyValueCell](../-fiori-key-value-cell.md), [ActionableKeyValueCell](../-actionable-key-value-cell.md) and [ExpandableKeyValueCell](../-expandable-key-value-cell.md). The default value is [TAG_VALUE](-companion/-t-a-g_-v-a-l-u-e.md). |
