//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../index.md)/[FioriButtonTestTagsManager](index.md)

# FioriButtonTestTagsManager

class [FioriButtonTestTagsManager](index.md)(val tags: [FioriButtonTestTags](../-fiori-button-test-tags/index.md) = FioriButtonTestTags.Builder().build())

Manages the test tags for the Fiori Button component.

This class provides a centralized way to access and manage the test tags associated with the Fiori Button component like: [FioriTextButton](../-fiori-text-button.md), [FioriTonalButton](../-fiori-tonal-button.md), [FioriStandardIconButton](../-fiori-standard-icon-button.md), [FioriFloatActionButton](../-fiori-float-action-button.md) etc,. It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [FioriButtonTestTags](../-fiori-button-test-tags/index.md) |
| [FioriButtonTestTags.Builder](../-fiori-button-test-tags/-builder/index.md) |
| [LocalFioriButtonTestTagsManager](../-local-fiori-button-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [FioriButtonTestTagsManager](-fiori-button-test-tags-manager.md) | [JVM]<br>constructor(tags: [FioriButtonTestTags](../-fiori-button-test-tags/index.md) = FioriButtonTestTags.Builder().build())<br>Creates a [FioriButtonTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [FioriButtonTestTags](../-fiori-button-test-tags/index.md)<br>An instance of [FioriButtonTestTags](../-fiori-button-test-tags/index.md) that holds the test tags for the Fiori Button Component. By default, it is initialized using the [FioriButtonTestTags.Builder](../-fiori-button-test-tags/-builder/index.md). |
