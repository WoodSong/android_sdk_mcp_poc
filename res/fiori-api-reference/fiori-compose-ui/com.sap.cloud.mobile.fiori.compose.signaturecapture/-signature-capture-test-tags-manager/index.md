//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture](../index.md)/[SignatureCaptureTestTagsManager](index.md)

# SignatureCaptureTestTagsManager

class [SignatureCaptureTestTagsManager](index.md)(val tags: [SignatureCaptureTestTags](../-signature-capture-test-tags/index.md) = SignatureCaptureTestTags.Builder().build())

Manages the test tags for [SignatureCapture](../-signature-capture.md), [FioriSignatureCapture](../-fiori-signature-capture.md), [SignatureFormCell](../-signature-form-cell.md) and [FioriSignatureCaptureInline](../-fiori-signature-capture-inline.md).

This class provides a centralized way to access and manage the test tags associated with the [SignatureCapture](../-signature-capture.md), [FioriSignatureCapture](../-fiori-signature-capture.md),[SignatureFormCell](../-signature-form-cell.md) and [FioriSignatureCaptureInline](../-fiori-signature-capture-inline.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [SignatureCaptureTestTags](../-signature-capture-test-tags/index.md) |
| [SignatureCaptureTestTags.Builder](../-signature-capture-test-tags/-builder/index.md) |
| [LocalSignatureCaptureTestTagsManager](../-local-signature-capture-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [SignatureCaptureTestTagsManager](-signature-capture-test-tags-manager.md) | [JVM]<br>constructor(tags: [SignatureCaptureTestTags](../-signature-capture-test-tags/index.md) = SignatureCaptureTestTags.Builder().build())<br>Creates a [SignatureCaptureTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [SignatureCaptureTestTags](../-signature-capture-test-tags/index.md)<br>An instance of [SignatureCaptureTestTags](../-signature-capture-test-tags/index.md) that holds the test tags for the [SignatureCapture](../-signature-capture.md), [FioriSignatureCapture](../-fiori-signature-capture.md), [SignatureFormCell](../-signature-form-cell.md) and [FioriSignatureCaptureInline](../-fiori-signature-capture-inline.md).. By default, it is initialized using the [SignatureCaptureTestTags.Builder](../-signature-capture-test-tags/-builder/index.md). |
