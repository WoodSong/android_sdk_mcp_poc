//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[DefaultFioriAttachmentItemRepository](index.md)

# DefaultFioriAttachmentItemRepository

class [DefaultFioriAttachmentItemRepository](index.md)(attachments: MutableList&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;) : [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md)

Default concrete class of [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md) and used by [FioriAttachmentViewModel](../-fiori-attachment-view-model/index.md)

#### Parameters

JVM

| | |
|---|---|
| attachments | mutable data list of [FioriAttachmentItem](../-fiori-attachment-item/index.md). You can use [rememberSaveableFioriAttachmentItemList](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/remember-saveable-fiori-attachment-item-list.md) composable function to get a saveable list. |

## Constructors

| | |
|---|---|
| [DefaultFioriAttachmentItemRepository](-default-fiori-attachment-item-repository.md) | [JVM]<br>constructor(attachments: MutableList&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;) |

## Functions

| Name | Summary |
|---|---|
| [addAll](add-all.md) | [JVM]<br>open suspend override fun [addAll](add-all.md)(attachments: List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;): List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;<br>Add all given data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) to [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md). |
| [fetch](fetch.md) | [JVM]<br>open suspend override fun [fetch](fetch.md)(): List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;<br>Fetch all available data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) |
| [remove](remove.md) | [JVM]<br>open suspend override fun [remove](remove.md)(attachment: [FioriAttachmentItem](../-fiori-attachment-item/index.md)): List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;<br>Remove the given data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) from [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md)<br>[JVM]<br>open suspend override fun [remove](remove.md)(index: Int): List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;<br>Remove the [FioriAttachmentItem](../-fiori-attachment-item/index.md) from [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md) by given index |
