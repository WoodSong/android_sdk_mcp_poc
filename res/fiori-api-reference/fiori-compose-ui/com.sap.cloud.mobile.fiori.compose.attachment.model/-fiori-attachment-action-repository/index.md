//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentActionRepository](index.md)

# FioriAttachmentActionRepository

interface [FioriAttachmentActionRepository](index.md)

The concrete class should provide the ability to fetch the data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) and was used by [FioriAttachmentViewModel](../-fiori-attachment-view-model/index.md)

#### Inheritors

| |
|---|
| [DefaultFioriAttachmentActionRepository](../-default-fiori-attachment-action-repository/index.md) |

## Functions

| Name | Summary |
|---|---|
| [addAll](add-all.md) | [JVM]<br>abstract suspend fun [addAll](add-all.md)(actions: List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;): List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;<br>Add all given data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) to [FioriAttachmentActionRepository](index.md). |
| [fetch](fetch.md) | [JVM]<br>abstract suspend fun [fetch](fetch.md)(): List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;<br>Fetch all available data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) |
| [remove](remove.md) | [JVM]<br>abstract suspend fun [remove](remove.md)(action: [FioriAttachmentAction](../-fiori-attachment-action/index.md)): List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;<br>Remove the given data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) from [FioriAttachmentActionRepository](index.md)<br>[JVM]<br>abstract suspend fun [remove](remove.md)(index: Int): List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;<br>Remove the [FioriAttachmentAction](../-fiori-attachment-action/index.md) from [FioriAttachmentActionRepository](index.md) by given index |
