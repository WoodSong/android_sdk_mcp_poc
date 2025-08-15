//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[Icon](index.md)

# Icon

sealed class [Icon](index.md)

A sealed class to make dealing with ImageVector and DrawableRes icons easier.

#### Inheritors

| |
|---|
| [ImageVectorIcon](-image-vector-icon/index.md) |
| [DrawableResourceIcon](-drawable-resource-icon/index.md) |

## Types

| Name | Summary |
|---|---|
| [DrawableResourceIcon](-drawable-resource-icon/index.md) | [JVM]<br>data class [DrawableResourceIcon](-drawable-resource-icon/index.md)(@DrawableResval id: Int) : [Icon](index.md) |
| [ImageVectorIcon](-image-vector-icon/index.md) | [JVM]<br>data class [ImageVectorIcon](-image-vector-icon/index.md)(val imageVector: ImageVector) : [Icon](index.md) |
