//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.profileheader.ui](../index.md)/[FioriProfileHeaderTestTags](index.md)

# FioriProfileHeaderTestTags

class [FioriProfileHeaderTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a FioriProfileHeader.

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriProfileHeaderTestTags.TAG_NAME,
useUnmergedTree = FioriProfileHeaderTestTags.isUseUnmergedTree(FioriProfileHeaderTestTags::nameTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriProfileHeaderTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.nameTag,
useUnmergedTree = FioriProfileHeaderTestTags.isUseUnmergedTree(FioriProfileHeaderTestTags::nameTag))
```

The default instance of [FioriProfileHeaderTestTags](index.md) was managed by [FioriProfileHeaderTestTagsManager](../-fiori-profile-header-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriProfileHeaderTestTags](index.md), to the Composition Local context [LocalFioriProfileHeaderTestTagsManager](../-local-fiori-profile-header-test-tags-manager.md) For example,

```kotlin
val newTags = FioriProfileHeaderTestTags.Builder().set(FioriProfileHeaderTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriProfileHeaderTestTagsManager provides FioriProfileHeaderTestTagsManager(newTags)) {
  // Composable Fiori Profile Header here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriProfileHeaderTestTagsManager](../-fiori-profile-header-test-tags-manager/index.md) |
| [LocalFioriProfileHeaderTestTagsManager](../-local-fiori-profile-header-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriProfileHeaderTestTags](index.md)&gt; <br>Builder class for constructing [FioriProfileHeaderTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [actionIdentifier](action-identifier.md) | [JVM]<br>val [actionIdentifier](action-identifier.md): String<br>the default identifier for a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a button which was for the FioriProfileHeader which don't has the composable 'profileAction'. The default value is [ID_ACTION](-companion/-i-d_-a-c-t-i-o-n.md). During runtime, an index starting from zero is appended to the identifier according to the count of 'contactActions' for FioriProfileHeader, resulting in the creation of an instance of [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). This [FioriProfileHeaderTestTags](index.md) will NOT keep the created instance at runtime. However, you still can use the resulting test tags to find the node for testing. For example, ID_ACTION.plus(0).plus(PREFIX_SEPARATOR).plus(FioriButtonTestTags.TAG_BUTTON) was the button for the first action button. |
| [advancedDescriptionTag](advanced-description-tag.md) | [JVM]<br>val [advancedDescriptionTag](advanced-description-tag.md): String<br>The test tag for an Text component that represents advanced description. The default value is [TAG_ADVANCED_DESC](-companion/-t-a-g_-a-d-v-a-n-c-e-d_-d-e-s-c.md). |
| [avatarImageTag](avatar-image-tag.md) | [JVM]<br>val [avatarImageTag](avatar-image-tag.md): String<br>tht test tag for an Image or Icon component that represents the avatar image. The default value is [TAG_AVATAR](-companion/-t-a-g_-a-v-a-t-a-r.md). |
| [descriptionTag](description-tag.md) | [JVM]<br>val [descriptionTag](description-tag.md): String<br>the test tag for a Text component that represents the description. The default value is [TAG_DESC](-companion/-t-a-g_-d-e-s-c.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [nameTag](name-tag.md) | [JVM]<br>val [nameTag](name-tag.md): String<br>the test tag for a Text component that represents the name. The default value is [TAG_NAME](-companion/-t-a-g_-n-a-m-e.md). |
| [titleTag](title-tag.md) | [JVM]<br>val [titleTag](title-tag.md): String<br>the test tag for an Text component that represents the title. The default value is [TAG_TITLE](-companion/-t-a-g_-t-i-t-l-e.md). |
