//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.banner](../index.md)/[FioriBannerTestTags](index.md)

# FioriBannerTestTags

class [FioriBannerTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriBanner](../-fiori-banner.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriBannerTestTags.TAG_LABEL,
useUnmergedTree = FioriBannerTestTags.isUseUnmergedTree(FioriBannerTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriBannerTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = FioriBannerTestTags.isUseUnmergedTree(FioriBannerTestTags::labelTag))
```

The default instance of [FioriBannerTestTags](index.md) was managed by [FioriBannerTestTagsManager](../-fiori-banner-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriBannerTestTags](index.md), to the Composition Local context [LocalFioriBannerTestTagsManager](../-local-fiori-banner-test-tags-manager.md) For example,

```kotlin
val newTags = FioriBannerTestTags.Builder().set(FioriBannerTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriBannerTestTagsManager provides FioriBannerTestTagsManager(newTags)) {
  // Composable Fiori Switch content here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriBannerTestTagsManager](../-fiori-banner-test-tags-manager/index.md) |
| [LocalFioriBannerTestTagsManager](../-local-fiori-banner-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriBannerTestTags](index.md)&gt; <br>Builder class for constructing [FioriBannerTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [avatarsContainerTag](avatars-container-tag.md) | [JVM]<br>val [avatarsContainerTag](avatars-container-tag.md): String<br>the test tag for a Box component that represents the success or error message text. The default value is [TAG_AVATARS_CONTAINER](-companion/-t-a-g_-a-v-a-t-a-r-s_-c-o-n-t-a-i-n-e-r.md). |
| [avatarsTags](avatars-tags.md) | [JVM]<br>val [avatarsTags](avatars-tags.md): [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md)<br>a [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md) used for [FioriAvatarSystem](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system.md) to display the avatar images with [BannerAvatar](../-banner-avatar.md).The default identifier is [ID_AVATARS](-companion/-i-d_-a-v-a-t-a-r-s.md) for this [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md) and its child [FioriAvatarTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-test-tags/index.md). |
| [iconTag](icon-tag.md) | [JVM]<br>val [iconTag](icon-tag.md): String<br>the test tag for an Icon component that represents the icon of [FioriBanner](../-fiori-banner.md), [Banner](../-banner.md). The default value is [TAG_ICON](-companion/-t-a-g_-i-c-o-n.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [primaryButtonTags](primary-button-tags.md) | [JVM]<br>val [primaryButtonTags](primary-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as the primary button for [FioriBanner](../-fiori-banner.md) and [Banner](../-banner.md). The default identifier is [ID_PRIMARY_BTN](-companion/-i-d_-p-r-i-m-a-r-y_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [secondaryButtonTags](secondary-button-tags.md) | [JVM]<br>val [secondaryButtonTags](secondary-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as the secondary button for [FioriBanner](../-fiori-banner.md) and [Banner](../-banner.md). The default identifier is [ID_SECONDARY_BTN](-companion/-i-d_-s-e-c-o-n-d-a-r-y_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [textTag](text-tag.md) | [JVM]<br>val [textTag](text-tag.md): String<br>the test tag for a Text component that represents the text of [FioriBanner](../-fiori-banner.md), [Banner](../-banner.md). The default value is [TAG_TEXT](-companion/-t-a-g_-t-e-x-t.md). |
