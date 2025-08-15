//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriIllustratedMessageDefaults](-fiori-illustrated-message-defaults/index.md) | [JVM]<br>object [FioriIllustratedMessageDefaults](-fiori-illustrated-message-defaults/index.md) |
| [FioriIllustratedMessageDimensions](-fiori-illustrated-message-dimensions/index.md) | [JVM]<br>interface [FioriIllustratedMessageDimensions](-fiori-illustrated-message-dimensions/index.md) |
| [FioriIllustratedMessageStyles](-fiori-illustrated-message-styles/index.md) | [JVM]<br>interface [FioriIllustratedMessageStyles](-fiori-illustrated-message-styles/index.md) |
| [FioriIllustratedMessageTestTags](-fiori-illustrated-message-test-tags/index.md) | [JVM]<br>class [FioriIllustratedMessageTestTags](-fiori-illustrated-message-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for [FioriIllustratedMessage](-fiori-illustrated-message.md). |
| [FioriIllustratedMessageTestTagsManager](-fiori-illustrated-message-test-tags-manager/index.md) | [JVM]<br>class [FioriIllustratedMessageTestTagsManager](-fiori-illustrated-message-test-tags-manager/index.md)(val tags: [FioriIllustratedMessageTestTags](-fiori-illustrated-message-test-tags/index.md) = FioriIllustratedMessageTestTags.Builder().build())<br>Manages the test tags for the [FioriIllustratedMessage](-fiori-illustrated-message.md) component. |
| [IllustratedMessageButtonType](-illustrated-message-button-type/index.md) | [JVM]<br>enum [IllustratedMessageButtonType](-illustrated-message-button-type/index.md) : Enum&lt;[IllustratedMessageButtonType](-illustrated-message-button-type/index.md)&gt; <br>Currently supported button types for the illustrated message. |

## Functions

| Name | Summary |
|---|---|
| [FioriIllustratedMessage](-fiori-illustrated-message.md) | [JVM]<br>@Composable<br>fun [FioriIllustratedMessage](-fiori-illustrated-message.md)(data: [FioriIllustratedMessageData](../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-fiori-illustrated-message-data/index.md), modifier: Modifier = Modifier, dimensions: [FioriIllustratedMessageDimensions](-fiori-illustrated-message-dimensions/index.md) = FioriIllustratedMessageDefaults.dimensions(         illustrationSize = data.illustrationSize     ), styles: [FioriIllustratedMessageStyles](-fiori-illustrated-message-styles/index.md) = FioriIllustratedMessageDefaults.styles())<br>The Composable function to draw an illustrated message for displaying different states in an app. |

## Properties

| Name | Summary |
|---|---|
| [LocalFioriIllustratedMessageTestTagsManager](-local-fiori-illustrated-message-test-tags-manager.md) | [JVM]<br>val [LocalFioriIllustratedMessageTestTagsManager](-local-fiori-illustrated-message-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriIllustratedMessageTestTagsManager](-fiori-illustrated-message-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriIllustratedMessageTestTagsManager](-fiori-illustrated-message-test-tags-manager/index.md). |
