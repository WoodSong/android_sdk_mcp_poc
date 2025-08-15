//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](index.md)/[FioriTabletDrawer](-fiori-tablet-drawer.md)

# FioriTabletDrawer

[JVM]\

@Composable

fun [FioriTabletDrawer](-fiori-tablet-drawer.md)(scrollState: ScrollState, drawerData: [FioriDrawerData](../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-drawer-data/index.md), modifier: Modifier = Modifier, drawerState: DrawerState? = null, colors: [FioriNavigationDrawerColors](-fiori-navigation-drawer-colors/index.md) = FioriDrawerDefaults.colors(), styles: [FioriNavigationDrawerStyles](-fiori-navigation-drawer-styles/index.md) = FioriDrawerDefaults.styles(), content: @Composable() -&gt; Unit)

An out of the box NavigationDrawer used for bigger screens. If a DrawerState is provided, then the Drawer is dismissible, permanent otherwise. Wraps [FioriPermanentNavigationDrawer](-fiori-permanent-navigation-drawer.md) and [FioriDismissibleNavigationDrawer](-fiori-dismissible-navigation-drawer.md) which wrap the Material 3 PermanentNavigationDrawer and DismissibleNavigationDrawer respectfully.

The [FioriNavigationDrawerTestTags](-fiori-navigation-drawer-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| scrollState | the current scroll state of the NavigationDrawer |
| drawerData | data that is used to generate the drawer content |
| content | app content (not contained in the NavigationDrawer) |
| modifier | see Modifier |
| drawerState | the current DrawerState of the NavigationDrawer |
| colors | colors for the NavigationDrawer |
| styles | styles for the NavigationDrawer |
