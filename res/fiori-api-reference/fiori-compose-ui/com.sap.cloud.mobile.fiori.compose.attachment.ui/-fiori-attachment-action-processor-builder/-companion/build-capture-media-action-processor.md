//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../../index.md)/[FioriAttachmentActionProcessorBuilder](../index.md)/[Companion](index.md)/[buildCaptureMediaActionProcessor](build-capture-media-action-processor.md)

# buildCaptureMediaActionProcessor

[JVM]\

@Composable

fun [~~buildCaptureMediaActionProcessor~~](build-capture-media-action-processor.md)(authority: String, isCaptureVideo: Boolean = false, resultHandler: [FioriAttachmentActionResultHandler](../../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler()): [FioriAttachmentActionProcessor](../../-fiori-attachment-action-processor/index.md)

---

### Deprecated

Deprecated

#### Replace with

```kotlin
FioriAttachmentActionProcessorBuilder.buildCaptureVideoActionProcessor or buildCapturePictureActionProcessor
```
---

Builds the [FioriAttachmentCaptureMediaActionProcessor](../../-fiori-attachment-capture-media-action-processor/index.md) which was used to capture the video or image via camera

#### Parameters

JVM

| | |
|---|---|
| authority | the file provider authority. SeeFileProvider.getUriForFile |
| isCaptureVideo | to capture video or image. True means to capture video. |
| resultHandler | a [FioriAttachmentActionResultHandler](../../-fiori-attachment-action-result-handler/index.md) use to attach the attachment |
