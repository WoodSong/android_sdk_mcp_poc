//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.labels.ui](../index.md)/[FioriStatusInfoLabelTestTags](index.md)

# FioriStatusInfoLabelTestTags

class [FioriStatusInfoLabelTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriStatusInfoLabel](../-fiori-status-info-label.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriStatusInfoLabelTestTags.TAG_ITEM_LABEL,
useUnmergedTree = FioriStatusInfoLabelTestTags.isUseUnmergedTree(FioriStatusInfoLabelTestTags::itemLabelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriStatusInfoLabelTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.itemLabelTag,
useUnmergedTree = FioriStatusInfoLabelTestTags.isUseUnmergedTree(FioriStatusInfoLabelTestTags::itemLabelTag))
```

The default instance of [FioriStatusInfoLabelTestTags](index.md) was managed by [FioriStatusInfoLabelTestTagsManager](../-fiori-status-info-label-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriStatusInfoLabelTestTags](index.md), to the Composition Local context [LocalFioriStatusInfoLabelTestTagsManager](../-local-fiori-status-info-label-test-tags-manager.md) For example,

```kotlin
val newTags = FioriStatusInfoLabelTestTags.Builder().set(FioriStatusInfoLabelTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriStatusInfoLabelTestTagsManager provides FioriStatusInfoLabelTestTagsManager(newTags)) {
  // Composable Status Info Label here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriStatusInfoLabelTestTagsManager](../-fiori-status-info-label-test-tags-manager/index.md) |
| [LocalFioriStatusInfoLabelTestTagsManager](../-local-fiori-status-info-label-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriStatusInfoLabelTestTags](index.md)&gt; <br>Builder class for constructing [FioriStatusInfoLabelTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [itemAvatarTags](item-avatar-tags.md) | [JVM]<br>val [itemAvatarTags](item-avatar-tags.md): [FioriAvatarTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-test-tags/index.md)<br>a [FioriAvatarTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-test-tags/index.md) for a [FioriAvatar](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar.md) component that represents the item's avatar when [FioriLabelIconType.AVATAR](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-icon-type/-a-v-a-t-a-r/index.md) is using for [FioriLabelItemData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-item-data/index.md). The default identifier is [ID_ITEM_AVATAR](-companion/-i-d_-i-t-e-m_-a-v-a-t-a-r.md) for this [FioriAvatarTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-test-tags/index.md). There might have multiple nodes can be found with the tag according to the [FioriStatusInfoLabelData.items](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/items.md) for [FioriStatusInfoLabel](../-fiori-status-info-label.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [itemIconTag](item-icon-tag.md) | [JVM]<br>val [itemIconTag](item-icon-tag.md): String<br>The test tag for an Icon or Image component that represents the icon or image when [FioriLabelIconType.ICON](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-icon-type/-i-c-o-n/index.md) or [FioriLabelIconType.IMAGE](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-icon-type/-i-m-a-g-e/index.md) is using for [FioriLabelItemData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-item-data/index.md). The default value is [TAG_ITEM_ICON](-companion/-t-a-g_-i-t-e-m_-i-c-o-n.md). There might have multiple nodes can be found with the tag according to the [FioriStatusInfoLabelData.items](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/items.md) for [FioriStatusInfoLabel](../-fiori-status-info-label.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [itemLabelTag](item-label-tag.md) | [JVM]<br>val [itemLabelTag](item-label-tag.md): String<br>the test tag for a Text component that represents item text label. The default value is [TAG_ITEM_LABEL](-companion/-t-a-g_-i-t-e-m_-l-a-b-e-l.md). There might have multiple nodes can be found with the tag according to the [FioriStatusInfoLabelData.items](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/items.md) for [FioriStatusInfoLabel](../-fiori-status-info-label.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. There might have multiple nodes can be found with the tag according to the [FioriStatusInfoLabelData.items](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/items.md) for [FioriStatusInfoLabel](../-fiori-status-info-label.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [itemSeparatorTag](item-separator-tag.md) | [JVM]<br>val [itemSeparatorTag](item-separator-tag.md): String<br>the test tag for a Text component that represents the item separator text. The default value is [TAG_ITEM_SEPARATOR](-companion/-t-a-g_-i-t-e-m_-s-e-p-a-r-a-t-o-r.md). There might have multiple nodes can be found with the tag according to the [FioriStatusInfoLabelData.items](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/items.md) for [FioriStatusInfoLabel](../-fiori-status-info-label.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
