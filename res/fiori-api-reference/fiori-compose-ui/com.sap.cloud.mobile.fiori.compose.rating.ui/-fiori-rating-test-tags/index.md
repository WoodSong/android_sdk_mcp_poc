//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.rating.ui](../index.md)/[FioriRatingTestTags](index.md)

# FioriRatingTestTags

class [FioriRatingTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriRatingTestTags](index.md) to represents the test tags for a [FioriRating](../-fiori-rating.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriRatingTestTags.TAG_LEADING_LABEL,
useUnmergedTree = FioriRatingTestTags.isUseUnmergedTree(FioriRatingTestTags::leadingLabelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriRatingTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.leadingLabelTag,
useUnmergedTree = FioriRatingTestTags.isUseUnmergedTree(FioriRatingTestTags::leadingLabelTag))
```

The default instance of [FioriRatingTestTags](index.md) was managed by [FioriRatingTestTagsManager](../-fiori-rating-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriRatingTestTags](index.md), to the Composition Local context [LocalFioriRatingTestTagsManager](../-local-fiori-rating-test-tags-manager.md) For example,

```kotlin
val newTags = FioriRatingTestTags.Builder().set(FioriRatingTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriRatingTestTagsManager provides FioriRatingTestTagsManager(newTags)) {
  // Composable Fiori Rating component
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriRatingTestTagsManager](../-fiori-rating-test-tags-manager/index.md) |
| [LocalFioriRatingTestTagsManager](../-local-fiori-rating-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriRatingTestTags](index.md)&gt; <br>Builder class for constructing [FioriRatingTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [containerTag](container-tag.md) | [JVM]<br>val [containerTag](container-tag.md): String<br>the test tag for a Column component that represents the container of [FioriRating](../-fiori-rating.md) to contains all rating content and the semantic node has contentDescription for the [FioriRating](../-fiori-rating.md).  The default value is [TAG_CONTAINER](-companion/-t-a-g_-c-o-n-t-a-i-n-e-r.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [leadingLabelTag](leading-label-tag.md) | [JVM]<br>val [leadingLabelTag](leading-label-tag.md): String<br>the test tag for a Text component that represents the leading label of [FioriRating](../-fiori-rating.md). The default value is [TAG_LEADING_LABEL](-companion/-t-a-g_-l-e-a-d-i-n-g_-l-a-b-e-l.md). |
| [ratingIconContainerTag](rating-icon-container-tag.md) | [JVM]<br>val [ratingIconContainerTag](rating-icon-container-tag.md): String<br>the test tag for a Box component that represents the container for a rating icon of [FioriRating](../-fiori-rating.md). There are 5 semantic node can be found and can has onClick event for editable [FioriRating](../-fiori-rating.md).  The default value is [TAG_RATING_ICON_CONTAINER](-companion/-t-a-g_-r-a-t-i-n-g_-i-c-o-n_-c-o-n-t-a-i-n-e-r.md) |
| [ratingIconTag](rating-icon-tag.md) | [JVM]<br>val [ratingIconTag](rating-icon-tag.md): String<br>the test tag for an Icon component that represents the rating icon of [FioriRating](../-fiori-rating.md). There are 5 semantic node can be found. The default value is [TAG_RATING_ICON](-companion/-t-a-g_-r-a-t-i-n-g_-i-c-o-n.md) |
| [trailingLabelTag](trailing-label-tag.md) | [JVM]<br>val [trailingLabelTag](trailing-label-tag.md): String<br>the test tag for a Text component that represents the trailing label of [FioriRating](../-fiori-rating.md). The default value is [TAG_TRAILING_LABEL](-companion/-t-a-g_-t-r-a-i-l-i-n-g_-l-a-b-e-l.md) |
