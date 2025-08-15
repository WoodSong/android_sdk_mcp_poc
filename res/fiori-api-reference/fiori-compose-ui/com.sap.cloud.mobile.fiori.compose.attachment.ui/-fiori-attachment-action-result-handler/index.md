//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentActionResultHandler](index.md)

# FioriAttachmentActionResultHandler

[JVM]\
open class [FioriAttachmentActionResultHandler](index.md)

The result handler was used by [FioriAttachmentActionProcessor](../-fiori-attachment-action-processor/index.md) to notify the attach event for [FioriAttachment](../-fiori-attachment.md)

You can inherit the class to override several methods for attachment resource format. E.g, by default, [FioriAttachment](../-fiori-attachment.md) only display the name for an attached resource. But, if you want to display more like the size of the attached resource, you can override the method onResultFormat like below:

override fun onResultFormat(uri: Uri, context: Context): FioriAttachmentItem? {         val item = super.onResultFormat(uri, context)         item?.let {             if (item.file.extension().contains(&quot;.zip&quot;))                 return null             else {                 item.secondaryInfo = if (item.file.mimeType().contains(&quot;pdf&quot;))                     item.file.extension()                         .plus(&quot;, ${item.file.formattedFileSize()}&quot;) else item.file.formattedFileSize()                 item.tertiaryInfo = item.file.formattedFileDate()             }         }

```kotlin
    return item
}
```

## Constructors

| | |
|---|---|
| [FioriAttachmentActionResultHandler](-fiori-attachment-action-result-handler.md) | [JVM]<br>constructor() |

## Functions

| Name | Summary |
|---|---|
| [onResultAttach](on-result-attach.md) | [JVM]<br>open fun [onResultAttach](on-result-attach.md)(attachmentResults: List&lt;[FioriAttachmentItem](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-item/index.md)&gt;)<br>open fun [onResultAttach](on-result-attach.md)(results: List&lt;Uri&gt;, context: Context)<br>The callback event for attach event with given attachments. |
| [onResultFormat](on-result-format.md) | [JVM]<br>open fun [onResultFormat](on-result-format.md)(uri: Uri, context: Context): [FioriAttachmentItem](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-item/index.md)?<br>Returns a formatted [FioriAttachmentItem](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-item/index.md) with given Uri |
| [removeObserver](remove-observer.md) | [JVM]<br>fun [removeObserver](remove-observer.md)(key: String)<br>Remove the observer with give key |
| [setObserver](set-observer.md) | [JVM]<br>fun [setObserver](set-observer.md)(key: String, observer: (List&lt;[FioriAttachmentItem](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-item/index.md)&gt;) -&gt; Unit)<br>Set the lambda expression with key in [FioriAttachmentActionResultHandler](index.md) as observer |
