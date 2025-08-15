//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](../index.md)/[FioriTextFieldTestTagsManager](index.md)

# FioriTextFieldTestTagsManager

class [FioriTextFieldTestTagsManager](index.md)(val tags: [FioriTextFieldTestTags](../-fiori-text-field-test-tags/index.md) = FioriTextFieldTestTags.Builder().build())

Manages the test tags for the Fiori Text Field component.

This class provides a centralized way to access and manage the test tags associated with the [FioriSimpleTextField](../-fiori-simple-text-field.md), [FioriNoteTextField](../-fiori-note-text-field.md), [FioriBarcodeScannerTextField](../-fiori-barcode-scanner-text-field.md) and [FioriPasswordTextField](../-fiori-password-text-field.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [FioriTextFieldTestTags](../-fiori-text-field-test-tags/index.md) |
| [FioriTextFieldTestTags.Builder](../-fiori-text-field-test-tags/-builder/index.md) |
| [LocalFioriTextFieldTestTagsManager](../-local-fiori-text-field-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [FioriTextFieldTestTagsManager](-fiori-text-field-test-tags-manager.md) | [JVM]<br>constructor(tags: [FioriTextFieldTestTags](../-fiori-text-field-test-tags/index.md) = FioriTextFieldTestTags.Builder().build())<br>Creates a [FioriTextFieldTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [FioriTextFieldTestTags](../-fiori-text-field-test-tags/index.md)<br>An instance of [FioriTextFieldTestTags](../-fiori-text-field-test-tags/index.md) that holds the test tags for the Fiori text field component. By default, it is initialized using the [FioriTextFieldTestTags.Builder](../-fiori-text-field-test-tags/-builder/index.md). |
