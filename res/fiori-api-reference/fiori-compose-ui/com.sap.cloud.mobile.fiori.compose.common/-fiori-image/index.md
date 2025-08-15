//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[FioriImage](index.md)

# FioriImage

data class [FioriImage](index.md)(val imageType: [ImageType](../-image-type/index.md), val resId: Int? = null, val drawable: Drawable? = null, val bitmap: Bitmap? = null, val url: String? = null, val contentDescription: String? = &quot;&quot;, val painterBuilder: @Composable() -&gt; Painter? = null, val contentScale: ContentScale = ContentScale.Fit, val color: Color? = null, val backgroundColor: Color = Color.Transparent) : [FioriImageResource](../-fiori-image-resource/index.md), Parcelable

Data class for an image.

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

## Constructors

| | |
|---|---|
| [FioriImage](-fiori-image.md) | [JVM]<br>constructor(resId: Int, contentDescription: String? = &quot;&quot;, color: Color? = null, contentScale: ContentScale = ContentScale.Fit, backgroundColor: Color = Color.Transparent)<br>Constructor for creating an image from resource id.<br>constructor(drawable: Drawable, contentDescription: String? = &quot;&quot;, color: Color? = null, contentScale: ContentScale = ContentScale.Fit, backgroundColor: Color = Color.Transparent)<br>Constructor for creating an image from drawable.<br>constructor(bitmap: Bitmap, contentDescription: String? = &quot;&quot;, color: Color? = null, contentScale: ContentScale = ContentScale.Fit, backgroundColor: Color = Color.Transparent)<br>Constructor for creating an image from bitmap.<br>constructor(url: String, contentDescription: String? = &quot;&quot;, color: Color? = null, contentScale: ContentScale = ContentScale.Fit, backgroundColor: Color = Color.Transparent)<br>Constructor for creating an image from URL.<br>constructor(contentDescription: String? = &quot;&quot;, color: Color? = null, contentScale: ContentScale = ContentScale.Fit, backgroundColor: Color = Color.Transparent, painterBuilder: @Composable() -&gt; Painter)<br>Constructor for creating an image from painter.<br>constructor(imageType: [ImageType](../-image-type/index.md), resId: Int? = null, drawable: Drawable? = null, bitmap: Bitmap? = null, url: String? = null, contentDescription: String? = &quot;&quot;, painterBuilder: @Composable() -&gt; Painter? = null, contentScale: ContentScale = ContentScale.Fit, color: Color? = null, backgroundColor: Color = Color.Transparent) |

## Types

| Name | Summary |
|---|---|
| [CREATOR](-c-r-e-a-t-o-r/index.md) | [JVM]<br>object [CREATOR](-c-r-e-a-t-o-r/index.md) : Parcelable.Creator&lt;[FioriImage](index.md)&gt; |

## Functions

| Name | Summary |
|---|---|
| [describeContents](describe-contents.md) | [JVM]<br>open override fun [describeContents](describe-contents.md)(): Int |
| [resolveSize](resolve-size.md) | [JVM]<br>fun [resolveSize](resolve-size.md)(context: Context, composeScope: CoroutineScope, sizeCallback: (Size) -&gt; Unit) |
| [toPainter](to-painter.md) | [JVM]<br>@Composable<br>open override fun [toPainter](to-painter.md)(): Painter<br>Convert the image to a Painter. |
| [writeToParcel](write-to-parcel.md) | [JVM]<br>open override fun [writeToParcel](write-to-parcel.md)(parcel: Parcel, flags: Int) |

## Properties

| Name | Summary |
|---|---|
| [backgroundColor](background-color.md) | [JVM]<br>val [backgroundColor](background-color.md): Color |
| [bitmap](bitmap.md) | [JVM]<br>val [bitmap](bitmap.md): Bitmap? = null |
| [color](color.md) | [JVM]<br>val [color](color.md): Color? = null |
| [contentDescription](content-description.md) | [JVM]<br>val [contentDescription](content-description.md): String? |
| [contentScale](content-scale.md) | [JVM]<br>val [contentScale](content-scale.md): ContentScale |
| [drawable](drawable.md) | [JVM]<br>val [drawable](drawable.md): Drawable? = null |
| [imageType](image-type.md) | [JVM]<br>val [imageType](image-type.md): [ImageType](../-image-type/index.md) |
| [painterBuilder](painter-builder.md) | [JVM]<br>val [painterBuilder](painter-builder.md): @Composable() -&gt; Painter? = null |
| [resId](res-id.md) | [JVM]<br>val [resId](res-id.md): Int? = null |
| [url](url.md) | [JVM]<br>val [url](url.md): String? = null |
