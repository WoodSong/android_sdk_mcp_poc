//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[FioriImage](index.md)/[FioriImage](-fiori-image.md)

# FioriImage

[JVM]\
constructor(resId: Int, contentDescription: String? = &quot;&quot;, color: Color? = null, contentScale: ContentScale = ContentScale.Fit, backgroundColor: Color = Color.Transparent)

Constructor for creating an image from resource id.

#### Parameters

JVM

| | |
|---|---|
| resId | the resource id of the image. |
| contentDescription | the content description that will be played by Accessibility service. |
| color | the tint color of the image. |
| contentScale | the scale rule of the image. Default is ContentScale.Fit. |
| backgroundColor | the background color of the image. Default is Color.Transparent. |

[JVM]\
constructor(drawable: Drawable, contentDescription: String? = &quot;&quot;, color: Color? = null, contentScale: ContentScale = ContentScale.Fit, backgroundColor: Color = Color.Transparent)

Constructor for creating an image from drawable.

#### Parameters

JVM

| | |
|---|---|
| drawable | the drawable of the image. |
| contentDescription | the content description that will be played by Accessibility service. |
| color | the tint color of the image. |
| contentScale | the scale rule of the image. Default is ContentScale.Fit. |
| backgroundColor | the background color of the image. Default is Color.Transparent. |

[JVM]\
constructor(bitmap: Bitmap, contentDescription: String? = &quot;&quot;, color: Color? = null, contentScale: ContentScale = ContentScale.Fit, backgroundColor: Color = Color.Transparent)

Constructor for creating an image from bitmap.

#### Parameters

JVM

| | |
|---|---|
| bitmap | the bitmap of the image. |
| contentDescription | the content description that will be played by Accessibility service. |
| color | the tint color of the image. |
| contentScale | the scale rule of the image. Default is ContentScale.Fit. |
| backgroundColor | the background color of the image. Default is Color.Transparent. |

[JVM]\
constructor(url: String, contentDescription: String? = &quot;&quot;, color: Color? = null, contentScale: ContentScale = ContentScale.Fit, backgroundColor: Color = Color.Transparent)

Constructor for creating an image from URL.

#### Parameters

JVM

| | |
|---|---|
| url | the url of the image. |
| contentDescription | the content description that will be played by Accessibility service. |
| color | the tint color of the image. |
| contentScale | the scale rule of the image. Default is ContentScale.Fit. |
| backgroundColor | the background color of the image. Default is Color.Transparent. |

[JVM]\
constructor(contentDescription: String? = &quot;&quot;, color: Color? = null, contentScale: ContentScale = ContentScale.Fit, backgroundColor: Color = Color.Transparent, painterBuilder: @Composable() -&gt; Painter)

Constructor for creating an image from painter.

#### Parameters

JVM

| | |
|---|---|
| contentDescription | the content description that will be played by Accessibility service. |
| color | the tint color of the image. |
| contentScale | the scale rule of the image. Default is ContentScale.Fit. |
| backgroundColor | the background color of the image. Default is Color.Transparent. |
| painterBuilder | a composable function that returns a Painter to draw the image. |

[JVM]\
constructor(imageType: [ImageType](../-image-type/index.md), resId: Int? = null, drawable: Drawable? = null, bitmap: Bitmap? = null, url: String? = null, contentDescription: String? = &quot;&quot;, painterBuilder: @Composable() -&gt; Painter? = null, contentScale: ContentScale = ContentScale.Fit, color: Color? = null, backgroundColor: Color = Color.Transparent)

#### Parameters

JVM

| | |
|---|---|
| imageType | the type of the image. |
| resId | the resource id of the image. |
| drawable | the drawable of the image. |
| bitmap | the bitmap of the image. |
| url | the url of the image. |
| contentDescription | the content description that will be played by Accessibility service. |
| painterBuilder | a composable function that returns a Painter to draw the image. |
| contentScale | the scale rule of the image. Default is ContentScale.Fit. |
| color | the tint color of the image. |
| backgroundColor | the background color of the image. Default is Color.Transparent. |
