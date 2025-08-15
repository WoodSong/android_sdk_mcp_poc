//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[FioriIcon](index.md)/[FioriIcon](-fiori-icon.md)

# FioriIcon

[JVM]\
constructor(resId: Int, tint: Color? = null, contentDescription: String? = &quot;&quot;, backgroundColor: Color = Color.Transparent)

Constructor for creating an icon from a resource id.

#### Parameters

JVM

| | |
|---|---|
| resId | the resource id of the icon. |
| tint | the tint color of the icon. |
| contentDescription | the content description that will be played by Accessibility service. |
| backgroundColor | the background color of the icon. Default is Color.Transparent. |

[JVM]\
constructor(bitmap: Bitmap, tint: Color? = null, contentDescription: String? = &quot;&quot;, backgroundColor: Color = Color.Transparent)

Constructor for creating an icon from a bitmap.

#### Parameters

JVM

| | |
|---|---|
| bitmap | the bitmap of the icon. |
| tint | the tint color of the icon. |
| contentDescription | the content description that will be played by Accessibility service. |
| backgroundColor | the background color of the icon. Default is Color.Transparent. |

[JVM]\
constructor(imageVector: ImageVector, tint: Color? = null, contentDescription: String? = &quot;&quot;, backgroundColor: Color = Color.Transparent)

Constructor for creating an icon from an image vector.

#### Parameters

JVM

| | |
|---|---|
| imageVector | the image vector of the icon. |
| tint | the tint color of the icon. |
| contentDescription | the content description that will be played by Accessibility service. |
| backgroundColor | the background color of the icon. Default is Color.Transparent. |

[JVM]\
constructor(tint: Color? = null, contentDescription: String? = &quot;&quot;, backgroundColor: Color = Color.Transparent, painterBuilder: @Composable() -&gt; Painter)

Constructor for creating an icon from a painter.

#### Parameters

JVM

| | |
|---|---|
| tint | the tint color of the icon. |
| contentDescription | the content description that will be played by Accessibility service. |
| backgroundColor | the background color of the icon. Default is Color.Transparent. |
| painterBuilder | a composable function that returns a Painter to draw the icon. |

[JVM]\
constructor(iconType: [IconType](../-icon-type/index.md), resId: Int? = null, bitmap: Bitmap? = null, imageVector: ImageVector? = null, tint: Color? = null, contentDescription: String? = &quot;&quot;, painterBuilder: @Composable() -&gt; Painter? = null, backgroundColor: Color = Color.Transparent)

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
