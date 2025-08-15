//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../../index.md)/[PainterBuilder](../index.md)/[Companion](index.md)/[build](build.md)

# build

[JVM]\

@Composable

fun [build](build.md)(icon: [FioriIcon](../../-fiori-icon/index.md)): Painter

Build a Painter instance from [FioriIcon](../../-fiori-icon/index.md). If the icon type is [IconType.RESOURCE](../../-icon-type/-r-e-s-o-u-r-c-e/index.md), then create a painter by painterResource. If the icon type is [IconType.BITMAP](../../-icon-type/-b-i-t-m-a-p/index.md), then create a painter by BitmapPainter. If the icon type is [IconType.IMAGEVECTOR](../../-icon-type/-i-m-a-g-e-v-e-c-t-o-r/index.md), then create a painter by rememberDrawablePainter. If the icon type is [IconType.PAINTER](../../-icon-type/-p-a-i-n-t-e-r/index.md), then create a painter by icon.painterBuilder().

#### Parameters

JVM

| | |
|---|---|
| icon | the [FioriIcon](../../-fiori-icon/index.md) object that will be converted to Painter |

[JVM]\

@Composable

fun [build](build.md)(image: [FioriImage](../../-fiori-image/index.md), urlRequestListener: ImageRequest.Listener? = null): Painter

Build a Painter instance from [FioriImage](../../-fiori-image/index.md). If the image type is [ImageType.RESOURCE](../../-image-type/-r-e-s-o-u-r-c-e/index.md), then create a painter by painterResource. If the image type is [ImageType.BITMAP](../../-image-type/-b-i-t-m-a-p/index.md), then create a painter by BitmapPainter. If the image type is [ImageType.DRAWABLE](../../-image-type/-d-r-a-w-a-b-l-e/index.md), then create a painter by rememberDrawablePainter. If the image type is [ImageType.URL](../../-image-type/-u-r-l/index.md), then create a painter by rememberAsyncImagePainter. If the image type is [ImageType.PAINTER](../../-image-type/-p-a-i-n-t-e-r/index.md), then create a painter by image.painterBuilder().

#### Parameters

JVM

| | |
|---|---|
| image | the [FioriImage](../../-fiori-image/index.md) object that will be converted to Painter. If the image is loading from URL, a default ImageLoader will be used for downloading the image. See [PainterBuilder.setupImageLoader](setup-image-loader.md) for configuring the default ImageLoader. |
| urlRequestListener | A set of callbacks for loading an Image from URL. |
