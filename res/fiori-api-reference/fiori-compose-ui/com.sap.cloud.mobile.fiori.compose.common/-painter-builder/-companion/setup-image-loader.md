//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../../index.md)/[PainterBuilder](../index.md)/[Companion](index.md)/[setupImageLoader](setup-image-loader.md)

# setupImageLoader

[JVM]\
fun [setupImageLoader](setup-image-loader.md)(context: Context, okHttpClient: OkHttpClient, isCacheEnabled: Boolean = true, memoryCachePercent: Double = MEM_CACHE_PERCENT)

Setup Image Loader to load image from internet. Note that an application will share a singleton Image Loader within the app, therefore you should only call this function once.

#### Parameters

JVM

| | |
|---|---|
| context | the global android context |
| okHttpClient | the OkHttpClient for downloading the image |
| isCacheEnabled | set true to enable cache for images from internet. |
| memoryCachePercent | maximum size of the memory cache as a percentage of this application's available memory. |
