//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectheader.ui](../index.md)/[FioriObjectHeaderTestTags](index.md)

# FioriObjectHeaderTestTags

class [FioriObjectHeaderTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriObjectHeader](../-fiori-object-header.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriObjectHeaderTestTags.TAG_TITLE,
useUnmergedTree = FioriObjectHeaderTestTags.isUseUnmergedTree(FioriObjectHeaderTestTags::titleTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriObjectHeaderTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.titleTag,
useUnmergedTree = FioriObjectHeaderTestTags.isUseUnmergedTree(FioriObjectHeaderTestTags::titleTag))
```

The default instance of [FioriObjectHeaderTestTags](index.md) was managed by [FioriObjectHeaderTestTagsManager](../-fiori-object-header-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriObjectHeaderTestTags](index.md), to the Composition Local context [LocalFioriObjectHeaderTestTagsManager](../-local-fiori-object-header-test-tags-manager.md) For example,

```kotlin
val newTags = FioriObjectHeaderTestTags.Builder().set(FioriObjectHeaderTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriObjectHeaderTestTagsManager provides FioriObjectHeaderTestTagsManager(newTags)) {
  // Composable Fiori Object Header here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriObjectHeaderTestTagsManager](../-fiori-object-header-test-tags-manager/index.md) |
| [LocalFioriObjectHeaderTestTagsManager](../-local-fiori-object-header-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriObjectHeaderTestTags](index.md)&gt; <br>Builder class for constructing [FioriObjectHeaderTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [accessoryKPILabelTag](accessory-k-p-i-label-tag.md) | [JVM]<br>val [accessoryKPILabelTag](accessory-k-p-i-label-tag.md): String<br>the test tag for a Text component that represents the KPI label. The default value is [TAG_KPI_LABEL](-companion/-t-a-g_-k-p-i_-l-a-b-e-l.md). |
| [accessoryKPITag](accessory-k-p-i-tag.md) | [JVM]<br>val [accessoryKPITag](accessory-k-p-i-tag.md): String<br>the test tag for a Text component that represents the KPI. The default value is [TAG_KPI](-companion/-t-a-g_-k-p-i.md) |
| [avatarImagesTags](avatar-images-tags.md) | [JVM]<br>val [avatarImagesTags](avatar-images-tags.md): [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md)<br>a [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md) used for a [FioriAvatarSystem](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system.md) to display avatar images in [FioriObjectHeader](../-fiori-object-header.md). The default identifier is [ID_AVATARS](-companion/-i-d_-a-v-a-t-a-r-s.md) for this [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md) and its child [FioriAvatarTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-test-tags/index.md). |
| [descriptionTag](description-tag.md) | [JVM]<br>val [descriptionTag](description-tag.md): String<br>the test tag for a [FioriMarkdownText](../../com.sap.cloud.mobile.fiori.compose.mdtext/-fiori-markdown-text.md) component that represents the description. The default value is [TAG_SUBTITLE](-companion/-t-a-g_-s-u-b-t-i-t-l-e.md). |
| [detailImageTags](detail-image-tags.md) | [JVM]<br>val [detailImageTags](detail-image-tags.md): [FioriAvatarTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-test-tags/index.md)<br>a [FioriAvatarTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-test-tags/index.md) used for a [FioriAvatar](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar.md) to display the detail image in [FioriObjectHeader](../-fiori-object-header.md). The default identifier is [ID_IMAGE](-companion/-i-d_-i-m-a-g-e.md) for this [FioriAvatarTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-test-tags/index.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [imageContainerTag](image-container-tag.md) | [JVM]<br>val [imageContainerTag](image-container-tag.md): String<br>the test tag for a Box component that represents the container to display the detail image or avatar images. The default value is [TAG_IMAGE_CONTAINER](-companion/-t-a-g_-i-m-a-g-e_-c-o-n-t-a-i-n-e-r.md). |
| [labelItemTags](label-item-tags.md) | [JVM]<br>val [labelItemTags](label-item-tags.md): [IconLabelTestTags](../-icon-label-test-tags/index.md)<br>a [IconLabelTestTags](../-icon-label-test-tags/index.md) used for [LabelItem](../-label-item.md) component that represents the label item. The default identifier is [ID_LABEL_ITEM](-companion/-i-d_-l-a-b-e-l_-i-t-e-m.md) for this [IconLabelTestTags](../-icon-label-test-tags/index.md) in this [FioriObjectHeaderTestTags](index.md). There might will be multiple semantics node found with this tag according to the 'labelItems' in [FioriObjectHeaderData](../../com.sap.cloud.mobile.fiori.compose.objectheader.model/-fiori-object-header-data/index.md). So, you might need use 'onAllNodesWithTag' to find the semantics node. |
| [pageIndicatorTag](page-indicator-tag.md) | [JVM]<br>val [pageIndicatorTag](page-indicator-tag.md): String<br>the test tag for a [FioriHorizontalPagerIndicator](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-horizontal-pager-indicator.md) component that represents the page indicator. The default value is [TAG_PAGE_INDICATOR](-companion/-t-a-g_-p-a-g-e_-i-n-d-i-c-a-t-o-r.md). |
| [statusLabelTags](status-label-tags.md) | [JVM]<br>val [statusLabelTags](status-label-tags.md): [IconLabelTestTags](../-icon-label-test-tags/index.md)<br>a [IconLabelTestTags](../-icon-label-test-tags/index.md) used for [StatusIconLabel](../-status-icon-label.md) component that represents the status label. The default identifier is [ID_STATUS_LABEL](-companion/-i-d_-s-t-a-t-u-s_-l-a-b-e-l.md) for this [IconLabelTestTags](../-icon-label-test-tags/index.md) in this [FioriObjectHeaderTestTags](index.md). |
| [subStatusLabelTags](sub-status-label-tags.md) | [JVM]<br>val [subStatusLabelTags](sub-status-label-tags.md): [IconLabelTestTags](../-icon-label-test-tags/index.md)<br>a [IconLabelTestTags](../-icon-label-test-tags/index.md) used for [StatusIconLabel](../-status-icon-label.md) component that represents the sub status label. The default identifier is [ID_SUB_STATUS_LABEL](-companion/-i-d_-s-u-b_-s-t-a-t-u-s_-l-a-b-e-l.md) for this [IconLabelTestTags](../-icon-label-test-tags/index.md). |
| [subtitleTag](subtitle-tag.md) | [JVM]<br>val [subtitleTag](subtitle-tag.md): String<br>the test tag for a [FioriMarkdownText](../../com.sap.cloud.mobile.fiori.compose.mdtext/-fiori-markdown-text.md) component that represents the subtitle. The default value is [TAG_SUBTITLE](-companion/-t-a-g_-s-u-b-t-i-t-l-e.md). |
| [tagsDataTags](tags-data-tags.md) | [JVM]<br>val [tagsDataTags](tags-data-tags.md): [FioriTagsRowTestTags](../../com.sap.cloud.mobile.fiori.compose.tag.ui/-fiori-tags-row-test-tags/index.md)<br>a [FioriTagsRowTestTags](../../com.sap.cloud.mobile.fiori.compose.tag.ui/-fiori-tags-row-test-tags/index.md) used for row tas in [FioriObjectHeader](../-fiori-object-header.md). The default identifier is [ID_TAGS](-companion/-i-d_-t-a-g-s.md) for this [FioriTagsRowTestTags](../../com.sap.cloud.mobile.fiori.compose.tag.ui/-fiori-tags-row-test-tags/index.md). |
| [titleTag](title-tag.md) | [JVM]<br>val [titleTag](title-tag.md): String<br>the test tag for a [FioriMarkdownText](../../com.sap.cloud.mobile.fiori.compose.mdtext/-fiori-markdown-text.md) component that represents the title. The default value is [TAG_TITLE](-companion/-t-a-g_-t-i-t-l-e.md) |
