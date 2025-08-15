//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentItemRepository](index.md)

# FioriAttachmentItemRepository

interface [FioriAttachmentItemRepository](index.md)

The concrete class should provide the ability to maintain the data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) and was used by [FioriAttachmentViewModel](../-fiori-attachment-view-model/index.md)

#### Inheritors

| |
|---|
| [DefaultFioriAttachmentItemRepository](../-default-fiori-attachment-item-repository/index.md) |

## Functions

| Name | Summary |
|---|---|
| [addAll](add-all.md) | [JVM]<br>abstract suspend fun [addAll](add-all.md)(attachments: List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;): List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;<br>Add all given data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) to [FioriAttachmentItemRepository](index.md). |
| [fetch](fetch.md) | [JVM]<br>abstract suspend fun [fetch](fetch.md)(): List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;<br>Fetch all available data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) |
| [remove](remove.md) | [JVM]<br>abstract suspend fun [remove](remove.md)(attachment: [FioriAttachmentItem](../-fiori-attachment-item/index.md)): List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;<br>Remove the given data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) from [FioriAttachmentItemRepository](index.md)<br>[JVM]<br>abstract suspend fun [remove](remove.md)(index: Int): List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;<br>Remove the [FioriAttachmentItem](../-fiori-attachment-item/index.md) from [FioriAttachmentItemRepository](index.md) by given index |
