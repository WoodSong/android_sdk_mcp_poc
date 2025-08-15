//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.illustratedmessage.model](../index.md)/[FioriIllustratedMessageData](index.md)

# FioriIllustratedMessageData

data class [FioriIllustratedMessageData](index.md)(val placement: [IllustratedMessagePlacement](../-illustrated-message-placement/index.md) = IllustratedMessagePlacement.VERTICAL, val illustrationSize: [IllustrationSize](../-illustration-size/index.md) = IllustrationSize.S, val headline: String, val image: [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)? = null, val description: String? = null, val largeTextSize: Boolean = false, val buttonContent: [FioriButtonContent](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md)? = null, var buttonOnClick: () -&gt; Unit? = null, val button2Content: [FioriButtonContent](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md)? = null, var button2OnClick: () -&gt; Unit? = null, val isVerticalButtonLayout: Boolean = true, val contentAlignment: [ContentAlignment](../-content-alignment/index.md) = ContentAlignment.CENTER, val shouldDynamicLayout: Boolean = true, val textAlignment: [ContentAlignment](../-content-alignment/index.md) = ContentAlignment.CENTER, val buttonAlignment: [ContentAlignment](../-content-alignment/index.md) = ContentAlignment.CENTER, val buttonEnabled: Boolean = true, val button2Enabled: Boolean = true) : Parcelable

The data class for FioriIllustratedMessage.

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

## Constructors

| | |
|---|---|
| [FioriIllustratedMessageData](-fiori-illustrated-message-data.md) | [JVM]<br>constructor(placement: [IllustratedMessagePlacement](../-illustrated-message-placement/index.md) = IllustratedMessagePlacement.VERTICAL, illustrationSize: [IllustrationSize](../-illustration-size/index.md) = IllustrationSize.S, headline: String, image: [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)? = null, description: String? = null, largeTextSize: Boolean = false, buttonContent: [FioriButtonContent](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md)? = null, buttonOnClick: () -&gt; Unit? = null, button2Content: [FioriButtonContent](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md)? = null, button2OnClick: () -&gt; Unit? = null, isVerticalButtonLayout: Boolean = true, contentAlignment: [ContentAlignment](../-content-alignment/index.md) = ContentAlignment.CENTER, shouldDynamicLayout: Boolean = true, textAlignment: [ContentAlignment](../-content-alignment/index.md) = ContentAlignment.CENTER, buttonAlignment: [ContentAlignment](../-content-alignment/index.md) = ContentAlignment.CENTER, buttonEnabled: Boolean = true, button2Enabled: Boolean = true) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [button2Content](button2-content.md) | [JVM]<br>val [button2Content](button2-content.md): [FioriButtonContent](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md)? = null |
| [button2Enabled](button2-enabled.md) | [JVM]<br>val [button2Enabled](button2-enabled.md): Boolean = true |
| [button2OnClick](button2-on-click.md) | [JVM]<br>var [button2OnClick](button2-on-click.md): () -&gt; Unit? |
| [buttonAlignment](button-alignment.md) | [JVM]<br>val [buttonAlignment](button-alignment.md): [ContentAlignment](../-content-alignment/index.md) |
| [buttonContent](button-content.md) | [JVM]<br>val [buttonContent](button-content.md): [FioriButtonContent](../../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md)? = null |
| [buttonEnabled](button-enabled.md) | [JVM]<br>val [buttonEnabled](button-enabled.md): Boolean = true |
| [buttonOnClick](button-on-click.md) | [JVM]<br>var [buttonOnClick](button-on-click.md): () -&gt; Unit? |
| [contentAlignment](content-alignment.md) | [JVM]<br>val [~~contentAlignment~~](content-alignment.md): [ContentAlignment](../-content-alignment/index.md) |
| [description](description.md) | [JVM]<br>val [description](description.md): String? = null |
| [headline](headline.md) | [JVM]<br>val [headline](headline.md): String |
| [illustrationSize](illustration-size.md) | [JVM]<br>val [illustrationSize](illustration-size.md): [IllustrationSize](../-illustration-size/index.md) |
| [image](image.md) | [JVM]<br>val [image](image.md): [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)? = null |
| [isVerticalButtonLayout](is-vertical-button-layout.md) | [JVM]<br>val [isVerticalButtonLayout](is-vertical-button-layout.md): Boolean = true |
| [largeTextSize](large-text-size.md) | [JVM]<br>val [largeTextSize](large-text-size.md): Boolean = false |
| [placement](placement.md) | [JVM]<br>val [placement](placement.md): [IllustratedMessagePlacement](../-illustrated-message-placement/index.md) |
| [shouldDynamicLayout](should-dynamic-layout.md) | [JVM]<br>val [shouldDynamicLayout](should-dynamic-layout.md): Boolean = true |
| [textAlignment](text-alignment.md) | [JVM]<br>val [textAlignment](text-alignment.md): [ContentAlignment](../-content-alignment/index.md) |
