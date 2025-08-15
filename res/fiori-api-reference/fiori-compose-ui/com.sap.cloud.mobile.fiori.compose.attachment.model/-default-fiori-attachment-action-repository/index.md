//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[DefaultFioriAttachmentActionRepository](index.md)

# DefaultFioriAttachmentActionRepository

[JVM]\
class [DefaultFioriAttachmentActionRepository](index.md)(actions: MutableList&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;) : [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md)

Default concrete class of [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md) and used by [FioriAttachmentViewModel](../-fiori-attachment-view-model/index.md)

## Constructors

| | |
|---|---|
| [DefaultFioriAttachmentActionRepository](-default-fiori-attachment-action-repository.md) | [JVM]<br>constructor(actions: MutableList&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;) |

## Functions

| Name | Summary |
|---|---|
| [addAll](add-all.md) | [JVM]<br>open suspend override fun [addAll](add-all.md)(actions: List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;): List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;<br>Add all given data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) to [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md). |
| [fetch](fetch.md) | [JVM]<br>open suspend override fun [fetch](fetch.md)(): List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;<br>Fetch all available data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) |
| [remove](remove.md) | [JVM]<br>open suspend override fun [remove](remove.md)(action: [FioriAttachmentAction](../-fiori-attachment-action/index.md)): List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;<br>Remove the given data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) from [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md)<br>[JVM]<br>open suspend override fun [remove](remove.md)(index: Int): List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;<br>Remove the [FioriAttachmentAction](../-fiori-attachment-action/index.md) from [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md) by given index |
