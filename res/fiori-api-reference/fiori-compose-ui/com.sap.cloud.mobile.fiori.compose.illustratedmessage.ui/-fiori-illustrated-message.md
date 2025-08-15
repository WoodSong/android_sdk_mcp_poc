//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui](index.md)/[FioriIllustratedMessage](-fiori-illustrated-message.md)

# FioriIllustratedMessage

[JVM]\

@Composable

fun [FioriIllustratedMessage](-fiori-illustrated-message.md)(data: [FioriIllustratedMessageData](../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-fiori-illustrated-message-data/index.md), modifier: Modifier = Modifier, dimensions: [FioriIllustratedMessageDimensions](-fiori-illustrated-message-dimensions/index.md) = FioriIllustratedMessageDefaults.dimensions(
        illustrationSize = data.illustrationSize
    ), styles: [FioriIllustratedMessageStyles](-fiori-illustrated-message-styles/index.md) = FioriIllustratedMessageDefaults.styles())

The Composable function to draw an illustrated message for displaying different states in an app.

The [FioriIllustratedMessageTestTags](-fiori-illustrated-message-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
|  | : styles, a [FioriIllustratedMessageStyles](-fiori-illustrated-message-styles/index.md) object specifying the styles of the component. |
