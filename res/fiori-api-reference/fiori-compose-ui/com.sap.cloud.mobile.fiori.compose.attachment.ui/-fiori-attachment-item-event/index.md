//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentItemEvent](index.md)

# FioriAttachmentItemEvent

data class [FioriAttachmentItemEvent](index.md)(val type: [FioriAttachmentItemEventType](../-fiori-attachment-item-event-type/index.md), val position: Int, val attachmentItem: [FioriAttachmentItem](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-item/index.md))

Data model class for the event for a [FioriAttachmentItem](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-item/index.md) in [FioriAttachment](../-fiori-attachment.md).

#### Parameters

JVM

| | |
|---|---|
| type | the event type See[FioriAttachmentItemEventType](../-fiori-attachment-item-event-type/index.md) |
| position | the position of the attachment item in the entry attachments collection |
| attachmentItem | the event source attachment item |

## Constructors

| | |
|---|---|
| [FioriAttachmentItemEvent](-fiori-attachment-item-event.md) | [JVM]<br>constructor(type: [FioriAttachmentItemEventType](../-fiori-attachment-item-event-type/index.md), position: Int, attachmentItem: [FioriAttachmentItem](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-item/index.md)) |

## Properties

| Name | Summary |
|---|---|
| [attachmentItem](attachment-item.md) | [JVM]<br>val [attachmentItem](attachment-item.md): [FioriAttachmentItem](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-item/index.md) |
| [position](position.md) | [JVM]<br>val [position](position.md): Int |
| [type](type.md) | [JVM]<br>val [type](type.md): [FioriAttachmentItemEventType](../-fiori-attachment-item-event-type/index.md) |
