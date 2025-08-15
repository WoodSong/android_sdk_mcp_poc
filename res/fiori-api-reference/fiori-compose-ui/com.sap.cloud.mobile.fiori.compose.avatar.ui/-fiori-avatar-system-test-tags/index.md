//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.avatar.ui](../index.md)/[FioriAvatarSystemTestTags](index.md)

# FioriAvatarSystemTestTags

class [FioriAvatarSystemTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriAvatarSystemTestTags](index.md) to represents the test tags for a [FioriAvatarSystem](../-fiori-avatar-system.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the group label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriAvatarSystemTestTags.TAG_GROUP_LABEL,
useUnmergedTree = FioriAvatarSystemTestTags.isUseUnmergedTree(FioriAvatarSystemTestTags::groupLabelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriAvatarSystemTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.groupLabelTag,
useUnmergedTree = FioriAvatarSystemTestTags.isUseUnmergedTree(FioriAvatarSystemTestTags::groupLabelTag))
```

The default instance of [FioriAvatarSystemTestTags](index.md) was managed by [FioriAvatarSystemTestTagsManager](../-fiori-avatar-system-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriAvatarSystemTestTags](index.md), to the Composition Local context [LocalFioriAvatarSystemTestTagsManager](../-local-fiori-avatar-system-test-tags-manager.md) For example,

```kotlin
val newTags = FioriAvatarSystemTestTags.Builder().set(FioriAvatarSystemTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriAvatarSystemTestTagsManager provides FioriAvatarSystemTestTagsManager(newTags)) {
  // Composable Fiori Avatar System here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriAvatarSystemTestTagsManager](../-fiori-avatar-system-test-tags-manager/index.md) |
| [LocalFioriAvatarSystemTestTagsManager](../-local-fiori-avatar-system-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriAvatarSystemTestTags](index.md)&gt; <br>Builder class for constructing [FioriAvatarSystemTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [avatarIdentifier](avatar-identifier.md) | [JVM]<br>val [avatarIdentifier](avatar-identifier.md): String<br>the identifier for a [FioriAvatarTestTags](../-fiori-avatar-test-tags/index.md) used for a [FioriAvatar](../-fiori-avatar.md) in [FioriAvatarSystem](../-fiori-avatar-system.md). The default value is [ID_AVATAR](-companion/-i-d_-a-v-a-t-a-r.md). |
| [avatarTags](avatar-tags.md) | [JVM]<br>val [avatarTags](avatar-tags.md): [FioriAvatarTestTags](../-fiori-avatar-test-tags/index.md)<br>a [FioriAvatarTestTags](../-fiori-avatar-test-tags/index.md) used for a [FioriAvatar](../-fiori-avatar.md) to display the avatar information in [FioriAvatarSystem](../-fiori-avatar-system.md). The [avatarIdentifier](avatar-identifier.md) was the identifier for this [FioriAvatarTestTags](../-fiori-avatar-test-tags/index.md). For [FioriAvatarType.SINGLE](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-type/-s-i-n-g-l-e/index.md), there has one [FioriAvatarTestTags](../-fiori-avatar-test-tags/index.md) for one [FioriAvatar](../-fiori-avatar.md), For [FioriAvatarType.DOUBLE](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-type/-d-o-u-b-l-e/index.md), there has two [FioriAvatarTestTags](../-fiori-avatar-test-tags/index.md) for two [FioriAvatar](../-fiori-avatar.md). For [FioriAvatarType.GROUP](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-type/-g-r-o-u-p/index.md), there has multiple [FioriAvatarTestTags](../-fiori-avatar-test-tags/index.md) for multiple [FioriAvatar](../-fiori-avatar.md). So, you might consider always use 'onAllNodesWithTag' to find the semantic nodes for [FioriAvatar](../-fiori-avatar.md). |
| [badgeIconTag](badge-icon-tag.md) | [JVM]<br>val [badgeIconTag](badge-icon-tag.md): String<br>the test tag for an Icon component that represent the badge icon when [FioriAvatarConstruct.hasBadge](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/has-badge.md) is true and [FioriAvatarConstruct.avatarBadge](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/avatar-badge.md) has data only for [FioriAvatarConstruct.type](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/type.md) was [FioriAvatarType.SINGLE](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-type/-s-i-n-g-l-e/index.md). The default value is [TAG_BADGE_ICON](-companion/-t-a-g_-b-a-d-g-e_-i-c-o-n.md). |
| [groupLabelTag](group-label-tag.md) | [JVM]<br>val [groupLabelTag](group-label-tag.md): String<br>the test tag for a Text component that represents group label with [FioriAvatarType.GROUP](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-type/-g-r-o-u-p/index.md) type in [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md) . The default value is [TAG_GROUP_LABEL](-companion/-t-a-g_-g-r-o-u-p_-l-a-b-e-l.md). |
| [groupNumberTag](group-number-tag.md) | [JVM]<br>val [groupNumberTag](group-number-tag.md): String<br>the test tag for a Text component that represents group number with [FioriAvatarType.GROUP](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-type/-g-r-o-u-p/index.md) type in [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md) when [FioriAvatarConstruct.groupDisplayNumber](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/group-display-number.md) is non-zero. The default value is [TAG_GROUP_NUMBER](-companion/-t-a-g_-g-r-o-u-p_-n-u-m-b-e-r.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
