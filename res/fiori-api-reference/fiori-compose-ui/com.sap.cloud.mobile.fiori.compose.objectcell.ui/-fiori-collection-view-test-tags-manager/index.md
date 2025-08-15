//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](../index.md)/[FioriCollectionViewTestTagsManager](index.md)

# FioriCollectionViewTestTagsManager

class [FioriCollectionViewTestTagsManager](index.md)(val tags: [FioriCollectionViewTestTags](../-fiori-collection-view-test-tags/index.md) = FioriCollectionViewTestTags.Builder().build())

Manages the test tags for the [FioriCollectionViewLine](../-fiori-collection-view-line.md) and [FioriCollectionViewGrid](../-fiori-collection-view-grid.md).

This class provides a centralized way to access and manage the test tags associated with the [FioriCollectionViewLine](../-fiori-collection-view-line.md) and [FioriCollectionViewGrid](../-fiori-collection-view-grid.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [FioriCollectionViewTestTags](../-fiori-collection-view-test-tags/index.md) |
| [FioriCollectionViewTestTags.Builder](../-fiori-collection-view-test-tags/-builder/index.md) |
| [LocalFioriCollectionViewTestTagsManager](../-local-fiori-collection-view-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [FioriCollectionViewTestTagsManager](-fiori-collection-view-test-tags-manager.md) | [JVM]<br>constructor(tags: [FioriCollectionViewTestTags](../-fiori-collection-view-test-tags/index.md) = FioriCollectionViewTestTags.Builder().build())<br>Creates a [FioriCollectionViewTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [FioriCollectionViewTestTags](../-fiori-collection-view-test-tags/index.md)<br>An instance of [FioriCollectionViewTestTags](../-fiori-collection-view-test-tags/index.md) that holds the test tags for the [FioriCollectionViewLine](../-fiori-collection-view-line.md) and [FioriCollectionViewGrid](../-fiori-collection-view-grid.md). By default, it is initialized using the [FioriCollectionViewTestTags.Builder](../-fiori-collection-view-test-tags/-builder/index.md). |
