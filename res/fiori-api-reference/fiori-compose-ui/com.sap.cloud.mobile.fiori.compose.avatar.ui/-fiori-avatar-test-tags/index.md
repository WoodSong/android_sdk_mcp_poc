//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.avatar.ui](../index.md)/[FioriAvatarTestTags](index.md)

# FioriAvatarTestTags

class [FioriAvatarTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriAvatarTestTags](index.md) to represents the test tags for a [FioriAvatar](../-fiori-avatar.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the avatar text semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriAvatarTestTags.TAG_AVATAR_TEXT,
useUnmergedTree = FioriAvatarTestTags.isUseUnmergedTree(FioriAvatarTestTags::textTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriAvatarTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.textTag,
useUnmergedTree = FioriAvatarTestTags.isUseUnmergedTree(FioriAvatarTestTags::textTag))
```

The default instance of [FioriAvatarTestTags](index.md) was managed by [FioriAvatarTestTagsManager](../-fiori-avatar-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriAvatarTestTags](index.md), to the Composition Local context [LocalFioriAvatarTestTagsManager](../-local-fiori-avatar-test-tags-manager.md) For example,

```kotlin
val newTags = FioriAvatarTestTags.Builder().set(FioriAvatarTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriAvatarTestTagsManager provides FioriAvatarTestTagsManager(newTags)) {
  // Composable Fiori Avatar here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriAvatarTestTagsManager](../-fiori-avatar-test-tags-manager/index.md) |
| [LocalFioriAvatarTestTagsManager](../-local-fiori-avatar-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriAvatarTestTags](index.md)&gt; <br>Builder class for constructing [FioriAvatarTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [imageTag](image-tag.md) | [JVM]<br>val [imageTag](image-tag.md): String<br>the test tag for an Icon component when [FioriAvatarData.icon](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/icon.md) is not-null or an Image when [FioriAvatarData.image](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/image.md) is not-null. The default value is [TAG_AVATAR_IMAGE](-companion/-t-a-g_-a-v-a-t-a-r_-i-m-a-g-e.md). |
| [textTag](text-tag.md) | [JVM]<br>val [textTag](text-tag.md): String<br>the test tag for a Text component that represents label. The default value is [TAG_AVATAR_TEXT](-companion/-t-a-g_-a-v-a-t-a-r_-t-e-x-t.md). |
