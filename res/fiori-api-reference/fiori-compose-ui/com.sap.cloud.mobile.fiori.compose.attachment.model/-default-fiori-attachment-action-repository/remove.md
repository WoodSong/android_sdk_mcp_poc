//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[DefaultFioriAttachmentActionRepository](index.md)/[remove](remove.md)

# remove

[JVM]\
open suspend override fun [remove](remove.md)(action: [FioriAttachmentAction](../-fiori-attachment-action/index.md)): List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;

Remove the given data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) from [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md)

It return all data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) in [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md)

#### Parameters

JVM

| | |
|---|---|
| action | the data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) was removing from [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md) |

[JVM]\
open suspend override fun [remove](remove.md)(index: Int): List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;

Remove the [FioriAttachmentAction](../-fiori-attachment-action/index.md) from [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md) by given index

It return all data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) in [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md)

#### Parameters

JVM

| | |
|---|---|
| index | the index of the data in the list fetched from [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md) |
