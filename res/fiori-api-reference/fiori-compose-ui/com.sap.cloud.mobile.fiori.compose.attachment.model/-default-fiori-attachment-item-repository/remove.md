//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[DefaultFioriAttachmentItemRepository](index.md)/[remove](remove.md)

# remove

[JVM]\
open suspend override fun [remove](remove.md)(attachment: [FioriAttachmentItem](../-fiori-attachment-item/index.md)): List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;

Remove the given data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) from [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md)

It return all data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) in [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md)

#### Parameters

JVM

| | |
|---|---|
| attachment | the data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) was removing from [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md) |

[JVM]\
open suspend override fun [remove](remove.md)(index: Int): List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;

Remove the [FioriAttachmentItem](../-fiori-attachment-item/index.md) from [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md) by given index

It return all data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) in [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md)

#### Parameters

JVM

| | |
|---|---|
| index | the index of the data in the list fetched from [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md) |
