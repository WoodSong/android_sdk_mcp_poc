//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.datepicker.ui](../index.md)/[DatePickerTestTagsManager](index.md)

# DatePickerTestTagsManager

class [DatePickerTestTagsManager](index.md)(val tags: [DatePickerTestTags](../-date-picker-test-tags/index.md) = DatePickerTestTags.Builder().build())

Manages the test tags for the [DatePicker](../-date-picker.md).

This class provides a centralized way to access and manage the test tags associated with the [DatePicker](../-date-picker.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [DatePickerTestTags](../-date-picker-test-tags/index.md) |
| [DatePickerTestTags.Builder](../-date-picker-test-tags/-builder/index.md) |
| [LocalDatePickerTestTagsManager](../-local-date-picker-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [DatePickerTestTagsManager](-date-picker-test-tags-manager.md) | [JVM]<br>constructor(tags: [DatePickerTestTags](../-date-picker-test-tags/index.md) = DatePickerTestTags.Builder().build())<br>Creates a [DatePickerTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [DatePickerTestTags](../-date-picker-test-tags/index.md)<br>An instance of [DatePickerTestTags](../-date-picker-test-tags/index.md) that holds the test tags for the [DatePicker](../-date-picker.md). By default, it is initialized using the [DatePickerTestTags.Builder](../-date-picker-test-tags/-builder/index.md). |
