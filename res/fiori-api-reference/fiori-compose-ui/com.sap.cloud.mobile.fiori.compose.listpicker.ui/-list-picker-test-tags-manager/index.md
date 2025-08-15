//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](../index.md)/[ListPickerTestTagsManager](index.md)

# ListPickerTestTagsManager

class [ListPickerTestTagsManager](index.md)(val tags: [ListPickerTestTags](../-list-picker-test-tags/index.md) = ListPickerTestTags.Builder().build())

Manages the test tags for the Fiori List Picker component.

This class provides a centralized way to access and manage the test tags associated with the [ListPicker](../-list-picker.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [ListPickerTestTags](../-list-picker-test-tags/index.md) |
| [ListPickerTestTags.Builder](../-list-picker-test-tags/-builder/index.md) |
| [LocalListPickerTestTagsManager](../-local-list-picker-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [ListPickerTestTagsManager](-list-picker-test-tags-manager.md) | [JVM]<br>constructor(tags: [ListPickerTestTags](../-list-picker-test-tags/index.md) = ListPickerTestTags.Builder().build())<br>Creates a [ListPickerTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [ListPickerTestTags](../-list-picker-test-tags/index.md)<br>An instance of [ListPickerTestTags](../-list-picker-test-tags/index.md) that holds the test tags for [ListPicker](../-list-picker.md). By default, it is initialized using the [ListPickerTestTags.Builder](../-list-picker-test-tags/-builder/index.md). |
