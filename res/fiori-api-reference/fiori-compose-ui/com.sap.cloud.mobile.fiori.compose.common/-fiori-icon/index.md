//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[FioriIcon](index.md)

# FioriIcon

data class [FioriIcon](index.md)(val iconType: [IconType](../-icon-type/index.md), val resId: Int? = null, val bitmap: Bitmap? = null, val imageVector: ImageVector? = null, val tint: Color? = null, val contentDescription: String? = &quot;&quot;, val painterBuilder: @Composable() -&gt; Painter? = null, val backgroundColor: Color = Color.Transparent) : [FioriImageResource](../-fiori-image-resource/index.md), Parcelable

Data class for an icon.

#### Parameters

JVM

| | |
|---|---|
| iconType | the type of the icon. |
| resId | the resource id of the icon. |
| bitmap | the bitmap of the icon. |
| imageVector | the image vector of the icon. |
| tint | the tint color of the icon. |
| contentDescription | the content description that will be played by Accessibility service. |
| painterBuilder | a composable function that returns a Painter to draw the icon. |
| backgroundColor | the background color of the icon. Default is Color.Transparent. |

## Constructors

| | |
|---|---|
| [FioriIcon](-fiori-icon.md) | [JVM]<br>constructor(resId: Int, tint: Color? = null, contentDescription: String? = &quot;&quot;, backgroundColor: Color = Color.Transparent)<br>Constructor for creating an icon from a resource id.<br>constructor(bitmap: Bitmap, tint: Color? = null, contentDescription: String? = &quot;&quot;, backgroundColor: Color = Color.Transparent)<br>Constructor for creating an icon from a bitmap.<br>constructor(imageVector: ImageVector, tint: Color? = null, contentDescription: String? = &quot;&quot;, backgroundColor: Color = Color.Transparent)<br>Constructor for creating an icon from an image vector.<br>constructor(tint: Color? = null, contentDescription: String? = &quot;&quot;, backgroundColor: Color = Color.Transparent, painterBuilder: @Composable() -&gt; Painter)<br>Constructor for creating an icon from a painter.<br>constructor(iconType: [IconType](../-icon-type/index.md), resId: Int? = null, bitmap: Bitmap? = null, imageVector: ImageVector? = null, tint: Color? = null, contentDescription: String? = &quot;&quot;, painterBuilder: @Composable() -&gt; Painter? = null, backgroundColor: Color = Color.Transparent) |

## Types

| Name | Summary |
|---|---|
| [CREATOR](-c-r-e-a-t-o-r/index.md) | [JVM]<br>object [CREATOR](-c-r-e-a-t-o-r/index.md) : Parcelable.Creator&lt;[FioriIcon](index.md)&gt; |

## Functions

| Name | Summary |
|---|---|
| [describeContents](describe-contents.md) | [JVM]<br>open override fun [describeContents](describe-contents.md)(): Int |
| [toPainter](to-painter.md) | [JVM]<br>@Composable<br>open override fun [toPainter](to-painter.md)(): Painter<br>Convert the icon to a Painter. |
| [writeToParcel](write-to-parcel.md) | [JVM]<br>open override fun [writeToParcel](write-to-parcel.md)(parcel: Parcel, flags: Int) |

## Properties

| Name | Summary |
|---|---|
| [backgroundColor](background-color.md) | [JVM]<br>val [backgroundColor](background-color.md): Color |
| [bitmap](bitmap.md) | [JVM]<br>val [bitmap](bitmap.md): Bitmap? = null |
| [contentDescription](content-description.md) | [JVM]<br>val [contentDescription](content-description.md): String? |
| [iconType](icon-type.md) | [JVM]<br>val [iconType](icon-type.md): [IconType](../-icon-type/index.md) |
| [imageVector](image-vector.md) | [JVM]<br>val [imageVector](image-vector.md): ImageVector? = null |
| [painterBuilder](painter-builder.md) | [JVM]<br>val [painterBuilder](painter-builder.md): @Composable() -&gt; Painter? = null |
| [resId](res-id.md) | [JVM]<br>val [resId](res-id.md): Int? = null |
| [tint](tint.md) | [JVM]<br>val [tint](tint.md): Color? = null |
