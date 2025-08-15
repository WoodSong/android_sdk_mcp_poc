//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectheader.ui](../index.md)/[IconLabelTestTagsManager](index.md)

# IconLabelTestTagsManager

class [IconLabelTestTagsManager](index.md)(val tags: [IconLabelTestTags](../-icon-label-test-tags/index.md) = IconLabelTestTags.Builder().build())

Manages the test tags for the [LabelItem](../-label-item.md)，[StatusIconLabel](../-status-icon-label.md).

This class provides a centralized way to access and manage the test tags associated with the [LabelItem](../-label-item.md)，[StatusIconLabel](../-status-icon-label.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [IconLabelTestTags](../-icon-label-test-tags/index.md) |
| [IconLabelTestTags.Builder](../-icon-label-test-tags/-builder/index.md) |
| [LocalIconLabelTestTagsManager](../-local-icon-label-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [IconLabelTestTagsManager](-icon-label-test-tags-manager.md) | [JVM]<br>constructor(tags: [IconLabelTestTags](../-icon-label-test-tags/index.md) = IconLabelTestTags.Builder().build())<br>Creates a [LocalIconLabelTestTagsManager](../-local-icon-label-test-tags-manager.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [IconLabelTestTags](../-icon-label-test-tags/index.md)<br>An instance of [IconLabelTestTags](../-icon-label-test-tags/index.md) that holds the test tags for the [LabelItem](../-label-item.md)，[StatusIconLabel](../-status-icon-label.md). By default, it is initialized using the [IconLabelTestTags.Builder](../-icon-label-test-tags/-builder/index.md). |
