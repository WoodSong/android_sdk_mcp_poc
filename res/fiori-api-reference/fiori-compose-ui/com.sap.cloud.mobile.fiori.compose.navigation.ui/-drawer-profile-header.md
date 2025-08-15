//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](index.md)/[DrawerProfileHeader](-drawer-profile-header.md)

# DrawerProfileHeader

[JVM]\

@Composable

fun [DrawerProfileHeader](-drawer-profile-header.md)(imageThumbnail: [ImageThumbnail](../com.sap.cloud.mobile.fiori.compose.common/-image-thumbnail/index.md), modifier: Modifier = Modifier, nameText: @Composable() -&gt; Unit? = null, detailsText: @Composable() -&gt; Unit? = null, styles: [FioriNavigationDrawerStyles](-fiori-navigation-drawer-styles/index.md) = FioriDrawerDefaults.styles())

A ProfileHeader intended to be placed in the upper section of a NavigationBar. Contains a mandatory image thumbnail and optional name and details text.

The [FioriNavigationDrawerTestTags](-fiori-navigation-drawer-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| imageThumbnail | the [ImageThumbnail](../com.sap.cloud.mobile.fiori.compose.common/-image-thumbnail/index.md) |
| modifier | optional Modifier |
| nameText | an optional composable to be displayed under the [ImageThumbnail](../com.sap.cloud.mobile.fiori.compose.common/-image-thumbnail/index.md) |
| detailsText | an optional composable to be displayed under the [ImageThumbnail](../com.sap.cloud.mobile.fiori.compose.common/-image-thumbnail/index.md) and [nameText](-drawer-profile-header.md) |
| styles | styles for the ProfileHeader |
