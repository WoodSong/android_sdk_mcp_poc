//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](index.md)/[FioriModalNavigationDrawer](-fiori-modal-navigation-drawer.md)

# FioriModalNavigationDrawer

[JVM]\

@Composable

fun [FioriModalNavigationDrawer](-fiori-modal-navigation-drawer.md)(scrollState: ScrollState, drawerState: DrawerState, drawerData: [FioriDrawerData](../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-drawer-data/index.md), modifier: Modifier = Modifier, colors: [FioriNavigationDrawerColors](-fiori-navigation-drawer-colors/index.md) = FioriDrawerDefaults.colors(), styles: [FioriNavigationDrawerStyles](-fiori-navigation-drawer-styles/index.md) = FioriDrawerDefaults.styles(), content: @Composable() -&gt; Unit)

An out of the box modal NavigationDrawer used for smaller screens. Wraps the Material 3 ModalNavigationDrawer.

The [FioriNavigationDrawerTestTags](-fiori-navigation-drawer-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| scrollState | the current ScrollState of the NavigationDrawer |
| drawerState | the current DrawerState of the NavigationDrawer |
| drawerData | data that is used to generate the drawer content |
| content | app content (not contained in the NavigationDrawer) |
| modifier | optional Modifier |
| colors | colors for the NavigationDrawer |
| styles | styles for the NavigationDrawer |

[JVM]\

@Composable

fun [FioriModalNavigationDrawer](-fiori-modal-navigation-drawer.md)(scrollState: ScrollState, drawerState: DrawerState, modifier: Modifier = Modifier, profileHeader: @Composable() -&gt; Unit? = null, headlineText: @Composable() -&gt; Unit? = null, drawerContent: @Composable() -&gt; Unit? = null, colors: [FioriNavigationDrawerColors](-fiori-navigation-drawer-colors/index.md) = FioriDrawerDefaults.colors(), styles: [FioriNavigationDrawerStyles](-fiori-navigation-drawer-styles/index.md) = FioriDrawerDefaults.styles(), content: @Composable() -&gt; Unit)

An out of the box modal NavigationDrawer used for smaller screens. Wraps the Material 3 ModalNavigationDrawer.

The [FioriNavigationDrawerTestTags](-fiori-navigation-drawer-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| scrollState | the current ScrollState of the NavigationDrawer |
| drawerState | the current DrawerState of the NavigationDrawer |
| content | app content (not contained in the NavigationDrawer) |
| modifier | optional Modifier |
| profileHeader | a composable to be displayed in the upper part of the drawer |
| headlineText | a composable to be displayed in the upper part of the drawer below the Profile Header |
| drawerContent | a composable displaying all [FioriNavigationDrawerItem](-fiori-navigation-drawer-item.md)s, [SectionHeader](-section-header.md)s, and Dividers |
| colors | colors for the NavigationDrawer |
| styles | styles for the NavigationDrawer |
