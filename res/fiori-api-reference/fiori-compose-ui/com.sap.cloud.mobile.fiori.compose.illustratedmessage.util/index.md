//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.illustratedmessage.util](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [IllustrationExample](-illustration-example/index.md) | [JVM]<br>enum [IllustrationExample](-illustration-example/index.md) : Enum&lt;[IllustrationExample](-illustration-example/index.md)&gt; |

## Functions

| Name | Summary |
|---|---|
| [generateFioriImageForIllustratedMessage](generate-fiori-image-for-illustrated-message.md) | [JVM]<br>fun [generateFioriImageForIllustratedMessage](generate-fiori-image-for-illustrated-message.md)(context: Context, size: [IllustrationSize](../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-illustration-size/index.md), illustrationName: String): [FioriImage](../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)?<br>A util method that generates a Fiori image based on the 'name' field in IllustratedMessage. [context](generate-fiori-image-for-illustrated-message.md) is used to call the system API to obtain the resource ID based on the file name. [size](generate-fiori-image-for-illustrated-message.md) specifies the display size [illustrationName](generate-fiori-image-for-illustrated-message.md) is the value of the 'illustrationName' field in IllustratedMessage. |
| [generateIllustratedMessageData](generate-illustrated-message-data.md) | [JVM]<br>fun [generateIllustratedMessageData](generate-illustrated-message-data.md)(placement: [IllustratedMessagePlacement](../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-illustrated-message-placement/index.md) = IllustratedMessagePlacement.VERTICAL, hasImage: Boolean = true, illustrationSize: [IllustrationSize](../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-illustration-size/index.md) = IllustrationSize.M, isLongHeadline: Boolean = false, hasDescription: Boolean = true, isLongDescription: Boolean = false, isLargeTextSize: Boolean = false, hasButton: Boolean = false, isLongButton: Boolean = false, buttonAction: () -&gt; Unit? = null, illustrationExample: [IllustrationExample](-illustration-example/index.md) = IllustrationExample.UNABLE_CONNECT, hasButton2: Boolean = false, button2Action: () -&gt; Unit? = null, isVerticalButtonLayout: Boolean = true, contentAlignment: [ContentAlignment](../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-content-alignment/index.md) = ContentAlignment.CENTER, textAlignment: [ContentAlignment](../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-content-alignment/index.md) = contentAlignment, buttonAlignment: [ContentAlignment](../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-content-alignment/index.md) = contentAlignment): [FioriIllustratedMessageData](../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-fiori-illustrated-message-data/index.md) |
