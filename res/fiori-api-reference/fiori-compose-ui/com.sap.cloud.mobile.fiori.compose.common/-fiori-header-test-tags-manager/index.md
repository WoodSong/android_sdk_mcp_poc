//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[FioriHeaderTestTagsManager](index.md)

# FioriHeaderTestTagsManager

class [FioriHeaderTestTagsManager](index.md)(val tags: [FioriHeaderTestTags](../-fiori-header-test-tags/index.md) = FioriHeaderTestTags.Builder().build())

Manages the test tags for the [FioriHeader](../-fiori-header.md).

This class provides a centralized way to access and manage the test tags associated with the [FioriHeader](../-fiori-header.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [FioriHeaderTestTags](../-fiori-header-test-tags/index.md) |
| [FioriHeaderTestTags.Builder](../-fiori-header-test-tags/-builder/index.md) |
| [LocalFioriHeaderTestTagsManager](../-local-fiori-header-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [FioriHeaderTestTagsManager](-fiori-header-test-tags-manager.md) | [JVM]<br>constructor(tags: [FioriHeaderTestTags](../-fiori-header-test-tags/index.md) = FioriHeaderTestTags.Builder().build())<br>Creates a [FioriHeaderTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [FioriHeaderTestTags](../-fiori-header-test-tags/index.md)<br>An instance of [FioriHeaderTestTags](../-fiori-header-test-tags/index.md) that holds the test tags for the [FioriHeader](../-fiori-header.md). By default, it is initialized using the [FioriHeaderTestTags.Builder](../-fiori-header-test-tags/-builder/index.md). |
