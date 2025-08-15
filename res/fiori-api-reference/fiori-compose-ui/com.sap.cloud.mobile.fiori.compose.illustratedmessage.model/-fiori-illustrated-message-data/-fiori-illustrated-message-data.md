//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.illustratedmessage.model](../index.md)/[FioriIllustratedMessageData](index.md)/[FioriIllustratedMessageData](-fiori-illustrated-message-data.md)

# FioriIllustratedMessageData

[JVM]\
constructor(placement: [IllustratedMessagePlacement](../-illustrated-message-placement/index.md) = IllustratedMessagePlacement.VERTICAL, illustrationSize: [IllustrationSize](../-illustration-size/index.md) = IllustrationSize.S, headline: String, image: [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)? = null, description: String? = null, largeTextSize: Boolean = false, buttonContent: [FioriButtonContent](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md)? = null, buttonOnClick: () -&gt; Unit? = null, button2Content: [FioriButtonContent](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md)? = null, button2OnClick: () -&gt; Unit? = null, isVerticalButtonLayout: Boolean = true, contentAlignment: [ContentAlignment](../-content-alignment/index.md) = ContentAlignment.CENTER, shouldDynamicLayout: Boolean = true, textAlignment: [ContentAlignment](../-content-alignment/index.md) = ContentAlignment.CENTER, buttonAlignment: [ContentAlignment](../-content-alignment/index.md) = ContentAlignment.CENTER, buttonEnabled: Boolean = true, button2Enabled: Boolean = true)

#### Parameters

JVM

| | |
|---|---|
| placement | , an enum for placement of the illustragted message, between VERTICAL and HORIZONTAL. |
| illustrationSize | , an enum for the size of the illustrated message. |
| headline | , a String for the headline of the illustrated message. |
| image | , an optional [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md) for display an image inside the illustrated message component. |
| description | , an optional String for the description of the illustrated message. |
| largeTextSize | , a Boolean determining if using large text size, default is false. |
| buttonContent | , an optional [FioriButtonContent](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md) for displaying an action button. |
| buttonOnClick | , an optional lambda function for the button click event. |
| button2Content | , support for additional button introduced in version 24.8, an optional [FioriButtonContent](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md) for displaying an action button. |
| isVerticalButtonLayout | a Boolean determining if using vertical button layout, horizontal otherwise. Default is true. |
| contentAlignment | is deprecated. Use textAlignment and/or buttonAlignment instead. |
| shouldDynamicLayout | if true, the layout will adjust if font size is too big, number of characters is too long, or illustration |
| textAlignment | an enum for the alignment of the text inside the illustrated message. |
| buttonAlignment | an enum for the alignment of the button inside the illustrated message. image is too big. False otherwise. |
