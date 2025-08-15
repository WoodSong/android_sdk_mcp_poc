//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](index.md)/[FioriDismissibleNavigationDrawer](-fiori-dismissible-navigation-drawer.md)

# FioriDismissibleNavigationDrawer

[JVM]\

@Composable

fun [FioriDismissibleNavigationDrawer](-fiori-dismissible-navigation-drawer.md)(scrollState: ScrollState, drawerState: DrawerState, modifier: Modifier = Modifier, profileHeader: @Composable() -&gt; Unit? = null, headlineText: @Composable() -&gt; Unit? = null, drawerContent: @Composable() -&gt; Unit? = null, gesturesEnabled: Boolean = true, colors: [FioriNavigationDrawerColors](-fiori-navigation-drawer-colors/index.md) = FioriDrawerDefaults.colors(), styles: [FioriNavigationDrawerStyles](-fiori-navigation-drawer-styles/index.md) = FioriDrawerDefaults.styles(), content: @Composable() -&gt; Unit)

An out of the box DismissibleNavigationDrawer used for bigger screens. Wraps the Material 3 PermanentNavigationDrawer.

#### Parameters

JVM

| | |
|---|---|
| scrollState | the current ScrollState of the NavigationDrawer |
| drawerState | the current DrawerState of the NavigationDrawer |
| modifier | optional Modifier |
| content | app content (not contained in the NavigationDrawer) |
| profileHeader | a composable to be displayed in the upper part of the drawer |
| headlineText | a composable to be displayed in the upper part of the drawer below the Profile Header |
| drawerContent | a composable displaying all [FioriNavigationDrawerItem](-fiori-navigation-drawer-item.md)s, [SectionHeader](-section-header.md)s, and Dividers |
| gesturesEnabled | true if gestures should be enabled, false otherwise |
| colors | colors for the NavigationDrawer |
| styles | styles for the NavigationDrawer |

#### See also

| | |
|---|---|
| [FioriPermanentNavigationDrawer](-fiori-permanent-navigation-drawer.md) | for a permanent drawer that stays open.<br>The [FioriNavigationDrawerTestTags](-fiori-navigation-drawer-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices. |
