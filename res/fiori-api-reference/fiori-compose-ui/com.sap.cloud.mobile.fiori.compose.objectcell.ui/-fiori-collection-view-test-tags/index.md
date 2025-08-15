//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](../index.md)/[FioriCollectionViewTestTags](index.md)

# FioriCollectionViewTestTags

class [FioriCollectionViewTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriCollectionViewLine](../-fiori-collection-view-line.md) and [FioriCollectionViewGrid](../-fiori-collection-view-grid.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriCollectionViewTestTags.TAG_HEADER_LABEL,
useUnmergedTree = FioriCollectionViewTestTags.isUseUnmergedTree(FioriCollectionViewTestTags::headerLabelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriCollectionViewTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.headerLabelTag,
useUnmergedTree = FioriCollectionViewTestTags.isUseUnmergedTree(FioriCollectionViewTestTags::headerLabelTag))
```

The default instance of [FioriCollectionViewTestTags](index.md) was managed by [FioriCollectionViewTestTagsManager](../-fiori-collection-view-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriCollectionViewTestTags](index.md), to the Composition Local context [LocalFioriCollectionViewTestTagsManager](../-local-fiori-collection-view-test-tags-manager.md) For example,

```kotlin
val newTags = FioriCollectionViewTestTags.Builder().set(FioriCollectionViewTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriCollectionViewTestTagsManager provides FioriCollectionViewTestTagsManager(newTags)) {
  // Composable Fiori Collection View here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriCollectionViewTestTagsManager](../-fiori-collection-view-test-tags-manager/index.md) |
| [LocalFioriCollectionViewTestTagsManager](../-local-fiori-collection-view-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriCollectionViewTestTags](index.md)&gt; <br>Builder class for constructing [FioriCollectionViewTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [footerButtonTags](footer-button-tags.md) | [JVM]<br>val [footerButtonTags](footer-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) component that represents the footer button. The default identifier is [ID_FOOTER_BTN](-companion/-i-d_-f-o-o-t-e-r_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [headerLabelTag](header-label-tag.md) | [JVM]<br>val [headerLabelTag](header-label-tag.md): String<br>the test tag for a Text component that represents the label. The default value is [TAG_HEADER_LABEL](-companion/-t-a-g_-h-e-a-d-e-r_-l-a-b-e-l.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [itemAvatarsTags](item-avatars-tags.md) | [JVM]<br>val [itemAvatarsTags](item-avatars-tags.md): [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md)<br>a [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md) for a [FioriAvatarSystem](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system.md) component that represents item's avatars. The default identifier is [ID_ITEM_AVATARS](-companion/-i-d_-i-t-e-m_-a-v-a-t-a-r-s.md) for this [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md). There may be multiple semantic nodes associated with this tag. Therefore, you should use the method 'onAllNodesWithTag' to locate the semantic node. |
| [itemHeadlineTag](item-headline-tag.md) | [JVM]<br>val [itemHeadlineTag](item-headline-tag.md): String<br>the test tag for an Text component that represents the item's headline. The default value is [TAG_ITEM_HEADLINE](-companion/-t-a-g_-i-t-e-m_-h-e-a-d-l-i-n-e.md). There may be multiple semantic nodes associated with this tag. Therefore, you should use the method 'onAllNodesWithTag' to locate the semantic node. |
| [itemStatusInfoTags](item-status-info-tags.md) | [JVM]<br>val [itemStatusInfoTags](item-status-info-tags.md): [FioriStatusInfoLabelTestTags](../../com.sap.cloud.mobile.fiori.compose.labels.ui/-fiori-status-info-label-test-tags/index.md)<br>a [FioriStatusInfoLabelTestTags](../../com.sap.cloud.mobile.fiori.compose.labels.ui/-fiori-status-info-label-test-tags/index.md) for a [FioriStatusInfoLabel](../../com.sap.cloud.mobile.fiori.compose.labels.ui/-fiori-status-info-label.md) component that represents item's status information. The default identifier is [ID_ITEM_STATUS_INFO](-companion/-i-d_-i-t-e-m_-s-t-a-t-u-s_-i-n-f-o.md) for this [FioriStatusInfoLabelTestTags](../../com.sap.cloud.mobile.fiori.compose.labels.ui/-fiori-status-info-label-test-tags/index.md). There may be multiple semantic nodes associated with this tag. Therefore, you should use the method 'onAllNodesWithTag' to locate the semantic node. |
| [itemSubHeadlineTag](item-sub-headline-tag.md) | [JVM]<br>val [itemSubHeadlineTag](item-sub-headline-tag.md): String<br>the test tag for a Text component that represents the item's sub-headline. The default value is [TAG_ITEM_SUB_HEADLINE](-companion/-t-a-g_-i-t-e-m_-s-u-b_-h-e-a-d-l-i-n-e.md). There may be multiple semantic nodes associated with this tag. Therefore, you should use the method 'onAllNodesWithTag' to locate the semantic node. |
| [itemTag](item-tag.md) | [JVM]<br>val [itemTag](item-tag.md): String<br>the test tag for a Column component used internally as the container to display content for [FioriCollectionViewData](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-collection-view-data/index.md). The default value is [TAG_ITEM](-companion/-t-a-g_-i-t-e-m.md). There may be multiple semantic nodes associated with this tag. Therefore, you should use the method 'onAllNodesWithTag' to locate the semantic node. |
