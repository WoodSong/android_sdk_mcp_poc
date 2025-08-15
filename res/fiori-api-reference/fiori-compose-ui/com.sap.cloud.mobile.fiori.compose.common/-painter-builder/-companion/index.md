//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../../index.md)/[PainterBuilder](../index.md)/[Companion](index.md)

# Companion

[JVM]\
object [Companion](index.md)

## Functions

| Name | Summary |
|---|---|
| [build](build.md) | [JVM]<br>@Composable<br>fun [build](build.md)(icon: [FioriIcon](../../-fiori-icon/index.md)): Painter<br>Build a Painter instance from [FioriIcon](../../-fiori-icon/index.md). If the icon type is [IconType.RESOURCE](../../-icon-type/-r-e-s-o-u-r-c-e/index.md), then create a painter by painterResource. If the icon type is [IconType.BITMAP](../../-icon-type/-b-i-t-m-a-p/index.md), then create a painter by BitmapPainter. If the icon type is [IconType.IMAGEVECTOR](../../-icon-type/-i-m-a-g-e-v-e-c-t-o-r/index.md), then create a painter by rememberDrawablePainter. If the icon type is [IconType.PAINTER](../../-icon-type/-p-a-i-n-t-e-r/index.md), then create a painter by icon.painterBuilder().<br>[JVM]<br>@Composable<br>fun [build](build.md)(image: [FioriImage](../../-fiori-image/index.md), urlRequestListener: ImageRequest.Listener? = null): Painter<br>Build a Painter instance from [FioriImage](../../-fiori-image/index.md). If the image type is [ImageType.RESOURCE](../../-image-type/-r-e-s-o-u-r-c-e/index.md), then create a painter by painterResource. If the image type is [ImageType.BITMAP](../../-image-type/-b-i-t-m-a-p/index.md), then create a painter by BitmapPainter. If the image type is [ImageType.DRAWABLE](../../-image-type/-d-r-a-w-a-b-l-e/index.md), then create a painter by rememberDrawablePainter. If the image type is [ImageType.URL](../../-image-type/-u-r-l/index.md), then create a painter by rememberAsyncImagePainter. If the image type is [ImageType.PAINTER](../../-image-type/-p-a-i-n-t-e-r/index.md), then create a painter by image.painterBuilder(). |
| [setupImageLoader](setup-image-loader.md) | [JVM]<br>fun [setupImageLoader](setup-image-loader.md)(context: Context, okHttpClient: OkHttpClient, isCacheEnabled: Boolean = true, memoryCachePercent: Double = MEM_CACHE_PERCENT)<br>Setup Image Loader to load image from internet. Note that an application will share a singleton Image Loader within the app, therefore you should only call this function once. |
