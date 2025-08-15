//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentViewModelFactory](index.md)

# FioriAttachmentViewModelFactory

class [FioriAttachmentViewModelFactory](index.md)(actionRepository: [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md), attachmentRepository: [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md)) : ViewModelProvider.Factory

ViewModelFactory for [FioriAttachmentViewModel](../-fiori-attachment-view-model/index.md)

#### Parameters

JVM

| | |
|---|---|
| actionRepository | an instance of concrete class of [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md) to provide all available data of [FioriAttachmentAction](../-fiori-attachment-action/index.md). See [DefaultFioriAttachmentActionRepository](../-default-fiori-attachment-action-repository/index.md) |
| attachmentRepository | an instance of concrete class of [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md) to provide all available data of [FioriAttachmentItem](../-fiori-attachment-item/index.md). See [DefaultFioriAttachmentItemRepository](../-default-fiori-attachment-item-repository/index.md) |

## Constructors

| | |
|---|---|
| [FioriAttachmentViewModelFactory](-fiori-attachment-view-model-factory.md) | [JVM]<br>constructor(actionRepository: [FioriAttachmentActionRepository](../-fiori-attachment-action-repository/index.md), attachmentRepository: [FioriAttachmentItemRepository](../-fiori-attachment-item-repository/index.md)) |

## Functions

| Name | Summary |
|---|---|
| [create](index.md#79759200%2FFunctions%2F1885615859) | [JVM]<br>open fun &lt;[T](index.md#79759200%2FFunctions%2F1885615859) : ViewModel&gt; [create](index.md#79759200%2FFunctions%2F1885615859)(modelClass: Class&lt;[T](index.md#79759200%2FFunctions%2F1885615859)&gt;, extras: CreationExtras): [T](index.md#79759200%2FFunctions%2F1885615859)<br>open fun &lt;[T](index.md#-1573469287%2FFunctions%2F1885615859) : ViewModel&gt; [create](index.md#-1573469287%2FFunctions%2F1885615859)(modelClass: KClass&lt;[T](index.md#-1573469287%2FFunctions%2F1885615859)&gt;, extras: CreationExtras): [T](index.md#-1573469287%2FFunctions%2F1885615859)<br>open override fun &lt;[T](create.md) : ViewModel&gt; [create](create.md)(modelClass: Class&lt;[T](create.md)&gt;): [T](create.md) |
