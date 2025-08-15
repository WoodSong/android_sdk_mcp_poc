//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.topbarmenu](../index.md)/[TopBarMenuTestTagsManager](index.md)

# TopBarMenuTestTagsManager

class [TopBarMenuTestTagsManager](index.md)(val tags: [TopBarMenuTestTags](../-top-bar-menu-test-tags/index.md) = TopBarMenuTestTags.Builder().build())

Manages the test tags for the [AutoTopBarMenu](../-auto-top-bar-menu.md) or [TopBarMenu](../-top-bar-menu.md).

This class provides a centralized way to access and manage the test tags associated with the [AutoTopBarMenu](../-auto-top-bar-menu.md) or [TopBarMenu](../-top-bar-menu.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [TopBarMenuTestTags](../-top-bar-menu-test-tags/index.md) |
| [TopBarMenuTestTags.Builder](../-top-bar-menu-test-tags/-builder/index.md) |
| [LocalTopBarMenuTestTagsManager](../-local-top-bar-menu-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [TopBarMenuTestTagsManager](-top-bar-menu-test-tags-manager.md) | [JVM]<br>constructor(tags: [TopBarMenuTestTags](../-top-bar-menu-test-tags/index.md) = TopBarMenuTestTags.Builder().build())<br>Creates a [TopBarMenuTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [TopBarMenuTestTags](../-top-bar-menu-test-tags/index.md)<br>An instance of [TopBarMenuTestTags](../-top-bar-menu-test-tags/index.md) that holds the test tags for [AutoTopBarMenu](../-auto-top-bar-menu.md) or [TopBarMenu](../-top-bar-menu.md). By default, it is initialized using the [TopBarMenuTestTags.Builder](../-top-bar-menu-test-tags/-builder/index.md). |
