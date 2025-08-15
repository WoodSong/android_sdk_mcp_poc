//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentViewModel](index.md)

# FioriAttachmentViewModel

open class [FioriAttachmentViewModel](index.md)(actionRepository: [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md), attachmentRepository: [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md)) : ViewModel

[FioriAttachmentViewModel](index.md) was a concrete class of ViewModel and used by [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md)

It provide the ability to fetch the 'attachment' data presented by [FioriAttachmentItem](../-fiori-attachment-item/index.md) and 'action' data presented by [FioriAttachmentAction](../-fiori-attachment-action/index.md) for [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md).

#### Parameters

JVM

| | |
|---|---|
| actionRepository | an instance of concrete class of [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md) to provide all available data of [FioriAttachmentAction](../-fiori-attachment-action/index.md). See [DefaultFioriAttachmentActionRepository](../-default-fiori-attachment-action-repository/index.md) |
| attachmentRepository | an instance of concrete class of [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md) to provide all available data of [FioriAttachmentItem](../-fiori-attachment-item/index.md). See [DefaultFioriAttachmentItemRepository](../-default-fiori-attachment-item-repository/index.md) |

## Constructors

| | |
|---|---|
| [FioriAttachmentViewModel](-fiori-attachment-view-model.md) | [JVM]<br>constructor(actionRepository: [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md), attachmentRepository: [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md)) |

## Functions

| Name | Summary |
|---|---|
| [addActions](add-actions.md) | [JVM]<br>open fun [addActions](add-actions.md)(actions: List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;)<br>Add given data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) to [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md) |
| [addAttachments](add-attachments.md) | [JVM]<br>open fun [addAttachments](add-attachments.md)(attachments: List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;)<br>Add given data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) to [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md) |
| [addCloseable](index.md#383812252%2FFunctions%2F1885615859) | [JVM]<br>open fun [addCloseable](index.md#383812252%2FFunctions%2F1885615859)(closeable: AutoCloseable)<br>fun [addCloseable](index.md#1722490497%2FFunctions%2F1885615859)(key: String, closeable: AutoCloseable) |
| [clearActions](clear-actions.md) | [JVM]<br>open fun [clearActions](clear-actions.md)()<br>Clear all actions |
| [clearAttachments](clear-attachments.md) | [JVM]<br>open fun [clearAttachments](clear-attachments.md)()<br>Clear all attachments |
| [fetchActions](fetch-actions.md) | [JVM]<br>open fun [fetchActions](fetch-actions.md)()<br>Fetch all available data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) |
| [fetchAttachments](fetch-attachments.md) | [JVM]<br>open fun [fetchAttachments](fetch-attachments.md)()<br>Fetch all available data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) |
| [getCloseable](index.md#1102255800%2FFunctions%2F1885615859) | [JVM]<br>fun &lt;[T](index.md#1102255800%2FFunctions%2F1885615859) : AutoCloseable&gt; [getCloseable](index.md#1102255800%2FFunctions%2F1885615859)(key: String): [T](index.md#1102255800%2FFunctions%2F1885615859)? |
| [removeAction](remove-action.md) | [JVM]<br>open fun [removeAction](remove-action.md)(action: [FioriAttachmentAction](../-fiori-attachment-action/index.md))<br>Remove the given data of [FioriAttachmentAction](../-fiori-attachment-action/index.md) from [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md)<br>[JVM]<br>open fun [removeAction](remove-action.md)(index: Int)<br>Remove the [FioriAttachmentAction](../-fiori-attachment-action/index.md) from [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md) by given index |
| [removeAttachment](remove-attachment.md) | [JVM]<br>open fun [removeAttachment](remove-attachment.md)(attachment: [FioriAttachmentItem](../-fiori-attachment-item/index.md))<br>Remove the given data of [FioriAttachmentItem](../-fiori-attachment-item/index.md) from [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md)<br>[JVM]<br>open fun [removeAttachment](remove-attachment.md)(index: Int)<br>Remove the [FioriAttachmentItem](../-fiori-attachment-item/index.md) from [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md) by given index |

## Properties

| Name | Summary |
|---|---|
| [actions](actions.md) | [JVM]<br>val [~~actions~~](actions.md): LiveData&lt;List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;&gt; |
| [actionsState](actions-state.md) | [JVM]<br>val [actionsState](actions-state.md): StateFlow&lt;List&lt;[FioriAttachmentAction](../-fiori-attachment-action/index.md)&gt;&gt; |
| [attachments](attachments.md) | [JVM]<br>val [~~attachments~~](attachments.md): LiveData&lt;List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;&gt; |
| [attachmentsState](attachments-state.md) | [JVM]<br>val [attachmentsState](attachments-state.md): StateFlow&lt;List&lt;[FioriAttachmentItem](../-fiori-attachment-item/index.md)&gt;&gt; |
